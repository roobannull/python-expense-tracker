"""A small command-line expense tracker built with Python's standard library.

Examples:
    python expense_tracker.py add 250 Food "Lunch with friends"
    python expense_tracker.py list
    python expense_tracker.py list --category Food
    python expense_tracker.py summary
    python expense_tracker.py summary --month 2026-12
    python expense_tracker.py delete 1
    python expense_tracker.py export expenses.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path


@dataclass
class Expense:
    """One expense entry."""

    id: int
    amount: float
    category: str
    description: str
    date: str  # ISO format: YYYY-MM-DD

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        # Raises ValueError if the date is not a real calendar date.
        date.fromisoformat(self.date)


class ExpenseTracker:
    """Store and query expenses in a JSON file."""

    def __init__(self, storage_path: str | Path = "expenses.json") -> None:
        self.storage_path = Path(storage_path)
        self.expenses: list[Expense] = self._load()

    def _load(self) -> list[Expense]:
        if not self.storage_path.exists():
            return []
        data = json.loads(self.storage_path.read_text(encoding="utf-8"))
        return [Expense(**item) for item in data]

    def _save(self) -> None:
        data = [asdict(expense) for expense in self.expenses]
        self.storage_path.write_text(
            json.dumps(data, indent=2), encoding="utf-8"
        )

    def add_expense(
        self,
        amount: float,
        category: str,
        description: str = "",
        expense_date: str | None = None,
    ) -> Expense:
        next_id = max((e.id for e in self.expenses), default=0) + 1
        expense = Expense(
            id=next_id,
            amount=round(float(amount), 2),
            category=category.strip().title(),
            description=description.strip(),
            date=expense_date or date.today().isoformat(),
        )
        self.expenses.append(expense)
        self._save()
        return expense

    def list_expenses(self, category: str | None = None) -> list[Expense]:
        expenses = sorted(self.expenses, key=lambda e: (e.date, e.id))
        if category:
            wanted = category.strip().lower()
            expenses = [e for e in expenses if e.category.lower() == wanted]
        return expenses

    def delete_expense(self, expense_id: int) -> bool:
        before = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        if len(self.expenses) == before:
            return False
        self._save()
        return True

    def total(self, month: str | None = None) -> float:
        return round(sum(e.amount for e in self._for_month(month)), 2)

    def summary_by_category(self, month: str | None = None) -> dict[str, float]:
        summary: dict[str, float] = defaultdict(float)
        for expense in self._for_month(month):
            summary[expense.category] += expense.amount
        return {
            category: round(amount, 2)
            for category, amount in sorted(
                summary.items(), key=lambda item: item[1], reverse=True
            )
        }

    def _for_month(self, month: str | None) -> list[Expense]:
        if not month:
            return list(self.expenses)
        # month is YYYY-MM, and expense dates start with that prefix.
        return [e for e in self.expenses if e.date.startswith(month)]

    def export_csv(self, output_path: str | Path) -> Path:
        path = Path(output_path)
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "date", "category", "description", "amount"])
            for e in self.list_expenses():
                writer.writerow([e.id, e.date, e.category, e.description, e.amount])
        return path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Track your daily expenses.")
    parser.add_argument(
        "--file",
        default="expenses.json",
        help="JSON file used for storage (default: expenses.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Add a new expense")
    add.add_argument("amount", type=float)
    add.add_argument("category")
    add.add_argument("description", nargs="?", default="")
    add.add_argument("--date", help="Date in YYYY-MM-DD format (default: today)")

    list_cmd = subparsers.add_parser("list", help="List expenses")
    list_cmd.add_argument("--category", help="Only show this category")

    summary = subparsers.add_parser("summary", help="Show totals by category")
    summary.add_argument("--month", help="Month in YYYY-MM format")

    delete = subparsers.add_parser("delete", help="Delete an expense by id")
    delete.add_argument("id", type=int)

    export = subparsers.add_parser("export", help="Export expenses to CSV")
    export.add_argument("output")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    tracker = ExpenseTracker(args.file)

    try:
        if args.command == "add":
            expense = tracker.add_expense(
                args.amount, args.category, args.description, args.date
            )
            print(
                f"Added #{expense.id}: {expense.category} - "
                f"{expense.amount:.2f} on {expense.date}"
            )

        elif args.command == "list":
            expenses = tracker.list_expenses(args.category)
            if not expenses:
                print("No expenses found.")
            for e in expenses:
                print(
                    f"#{e.id}  {e.date}  {e.category:<15} "
                    f"{e.amount:>10.2f}  {e.description}"
                )

        elif args.command == "summary":
            summary = tracker.summary_by_category(args.month)
            if not summary:
                print("No expenses found for that period.")
            for category, amount in summary.items():
                print(f"{category:<15} {amount:>10.2f}")
            print("-" * 27)
            print(f"{'Total':<15} {tracker.total(args.month):>10.2f}")

        elif args.command == "delete":
            if tracker.delete_expense(args.id):
                print(f"Deleted expense #{args.id}.")
            else:
                print(f"No expense found with id #{args.id}.")

        elif args.command == "export":
            path = tracker.export_csv(args.output)
            print(f"Exported {len(tracker.expenses)} expenses to {path}.")

    except ValueError as error:
        raise SystemExit(f"Error: {error}") from error


if __name__ == "__main__":
    main()
