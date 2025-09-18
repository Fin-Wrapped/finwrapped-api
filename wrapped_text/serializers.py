from typing import Any, Dict, List


class TransactionValidator:
    """Simple validator for transaction data"""

    @staticmethod
    def validate_transaction(transaction: Dict[str, Any]) -> Dict[str, Any]:
        """Validate a single transaction"""
        required_fields = [
            "name",
            "category",
            "date",
            "amount",
            "timestamp",
            "messageId",
        ]

        # Check required fields
        for field in required_fields:
            if field not in transaction:
                raise ValueError(f"Missing required field: {field}")

        # Validate data types
        if not isinstance(transaction["name"], str):
            raise ValueError("name must be a string")

        if not isinstance(transaction["category"], str):
            raise ValueError("category must be a string")

        if not isinstance(transaction["date"], str):
            raise ValueError("date must be a string")

        if not isinstance(transaction["amount"], (int, float)):
            raise ValueError("amount must be a number")

        if not isinstance(transaction["messageId"], str):
            raise ValueError("messageId must be a string")

        # Validate amount is positive
        if transaction["amount"] <= 0:
            raise ValueError("amount must be positive")

        return transaction

    @staticmethod
    def validate_transactions(
        transactions: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """Validate a list of transactions"""
        if not isinstance(transactions, list):
            raise ValueError("transactions must be a list")

        if not transactions:
            raise ValueError("transactions list cannot be empty")

        validated_transactions = []
        for i, transaction in enumerate(transactions):
            try:
                validated_transactions.append(
                    TransactionValidator.validate_transaction(transaction)
                )
            except ValueError as e:
                raise ValueError(f"Transaction {i}: {str(e)}")

        return validated_transactions
