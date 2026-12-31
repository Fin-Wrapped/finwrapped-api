import copy
import json
from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase

from . import wallet

NOTES = {
    "period": "week",
    "notes": [
        {"id": "total", "fact": "Total spent this week: GH₵ 1,448 in 8 payments."},
        {"id": "biggest", "fact": "Biggest payment: GH₵ 150 to {person1} on Monday."},
        {"id": "late", "fact": "Paid GH₵ 40 at 1:12 AM on Saturday."},
    ],
    "has_name": True,
}


def line(text, about="", replies=(), if_silent=""):
    return {
        "text": text,
        "about": about,
        "mood": "quiet",
        "replies": list(replies),
        "if_silent": if_silent,
    }


TALK = {
    "lines": [
        line("{name}. Your wallet has questions about Saturday."),
        line("*1:12 AM*", "late"),
        line(
            "What was going on?",
            "late",
            [
                {"label": "I was hungry", "then": ["Say no more."]},
                {"label": "Long story", "then": ["Your wallet has time.", "It’s a wallet."]},
            ],
            "Okay. Your wallet won’t tell.",
        ),
        line("Then *GH₵ 150* to {person1}. They’d better remember you.", "biggest"),
        line("*GH₵ 1448* left your wallet. None of it waved.", "total"),
    ],
    "quote": "Your wallet won’t mention Saturday.",
}


class FakeGemini:
    """Answers with each of these in turn, and keeps what it was asked."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.asked = []
        self.models_used = []
        self.models = self

    def generate_content(self, model, config, contents):
        self.asked.append(contents)
        self.models_used.append(model)
        answer = self.answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return SimpleNamespace(
            text=answer if isinstance(answer, str) else json.dumps(answer)
        )


class WalletTalkTests(SimpleTestCase):
    def talk(self, gemini, body=NOTES):
        with patch("wrapped_text.views.client", gemini):
            return self.client.post(
                "/api/wrapped/talk/", json.dumps(body), content_type="application/json"
            )

    def changed(self, change):
        talk = copy.deepcopy(TALK)
        change(talk)
        return talk

    def test_a_good_talk_comes_back(self):
        response = self.talk(FakeGemini(TALK))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), TALK)

    def test_what_is_wrong_is_caught(self):
        def text(value):
            return lambda t: t["lines"][1].update(text=value)

        for change in (
            text("You spent GH₵ 151 there."),
            text("It was 12% more."),
            text("GH₵ 8 gone."),
            text("At 1:40 AM."),
            text("Four in the morning."),
            text("Four times, you went back."),
            text("Try the 50/30/20 rule."),
            text("Your top category was food."),
            text("You should rest."),
            text("Were you eating for two?"),
            text("You keep your secrets."),
            text("I felt that one."),
            text("That one was for us."),
            lambda t: t.update(quote="You never call me"),
            text("Now it can hear itself fold."),
            text("Then {person2} came along."),
            text(""),
            text("word " * 40),
            lambda t: t.update(quote="GH₵ 150 well spent"),
            lambda t: t.update(quote="{person1} owes you"),
            lambda t: t["lines"][2]["replies"].pop(),
            lambda t: t["lines"][2]["replies"][0].update(then=[]),
            lambda t: t["lines"][2]["replies"][0].update(then=["GH₵ 9 of noodles"]),
            lambda t: t["lines"][2]["replies"][0].update(label="x" * 40),
            lambda t: t["lines"].pop(0) and t["lines"].pop(0),
            lambda t: t["lines"][0].pop("replies"),
        ):
            talk = self.changed(change)
            self.assertTrue(wallet.problems(talk, wallet.read_request(NOTES)), talk)
        self.assertEqual(wallet.problems(TALK, wallet.read_request(NOTES)), [])
        later = json.loads(json.dumps(NOTES).replace("1:12", "3:12"))
        for fine in ("Three in the morning.", "At 3 AM, no less."):
            talk = self.changed(text(fine))
            self.assertEqual(wallet.problems(talk, wallet.read_request(later)), [])

    def test_a_bad_talk_gets_one_more_try_and_is_told_why(self):
        bad = self.changed(lambda t: t["lines"][1].update(text="GH₵ 999 gone"))
        gemini = FakeGemini(bad, TALK)
        self.assertEqual(self.talk(gemini).status_code, 200)
        self.assertIn("999 is not in the notes", gemini.asked[1])

    def test_it_never_makes_something_up_when_gemini_fails(self):
        for answers in (
            ("not json", "not json"),
            [RuntimeError("quota")] * len(wallet.MODELS),
        ):
            with patch("builtins.print"):
                response = self.talk(FakeGemini(*answers))
            self.assertEqual(response.status_code, 502)
            self.assertNotIn("lines", response.json())

    def test_a_busy_model_is_followed_by_the_next(self):
        gemini = FakeGemini(RuntimeError("busy"), RuntimeError("busy"), TALK)
        with patch("builtins.print"), patch.object(wallet, "MODELS", ["a", "a", "b"]):
            self.assertEqual(self.talk(gemini).status_code, 200)
        self.assertEqual(gemini.models_used, ["a", "a", "b"])

    def test_no_new_try_once_it_has_taken_too_long(self):
        gemini = FakeGemini(RuntimeError("slow"), TALK)
        with patch("builtins.print"), patch.object(wallet, "LAST_TRY_SECONDS", 0.0):
            self.assertEqual(self.talk(gemini).status_code, 502)

    def test_the_prompt_knows_what_was_said_and_who_it_is_talking_to(self):
        gemini = FakeGemini(TALK, TALK)
        self.talk(gemini, {**NOTES, "said_before": ["Your wallet’s hinges hurt."]})
        self.assertIn("Your wallet’s hinges hurt.", gemini.asked[0])
        self.assertIn("Do not introduce it", gemini.asked[0])
        self.assertIn("[late] Paid GH₵ 40", gemini.asked[0])
        plain = {**NOTES, "is_first": True, "has_name": False}
        talk = self.changed(lambda t: t["lines"][0].update(text="Your wallet has news."))
        self.talk(FakeGemini(talk), plain)
        prompt = wallet.build_prompt(wallet.read_request(plain))
        self.assertIn("first time", prompt)
        self.assertIn("do not use {name}", prompt)

    def test_bad_requests_never_reach_gemini(self):
        for body in (
            {},
            [],
            {**NOTES, "period": "decade"},
            {**NOTES, "notes": []},
            {**NOTES, "notes": [{"id": "x"}]},
            {**NOTES, "notes": [{"id": "x", "fact": "y" * 400}]},
            {**NOTES, "notes": NOTES["notes"] * 9},
            {**NOTES, "said_before": "hello"},
        ):
            self.assertEqual(self.talk(FakeGemini(), body).status_code, 400, body)
        self.assertEqual(self.client.get("/api/wrapped/talk/").status_code, 405)
