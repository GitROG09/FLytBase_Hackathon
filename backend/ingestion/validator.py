from datetime import datetime
from typing import Any


def validate_accounts(accounts: list[dict[str, Any]]) -> list[str]:
    errors = []

    required_fields = [
        "id",
        "account_id",
        "name",
        "category",
        "vertical",
    ]

    seen_ids = set()

    for index, account in enumerate(accounts):
        prefix = f"Account[{index}]"

        for field in required_fields:
            if not account.get(field):
                errors.append(
                    f"{prefix}: missing required field '{field}'"
                )

        account_id = account.get("id")

        if account_id in seen_ids:
            errors.append(
                f"{prefix}: duplicate account id '{account_id}'"
            )

        seen_ids.add(account_id)

        arr = account.get("arr")

        if not isinstance(arr, (int, float)):
            errors.append(
                f"{prefix}: ARR must be numeric"
            )
        elif arr < 0:
            errors.append(
                f"{prefix}: ARR cannot be negative"
            )

    return errors


def validate_documents(
    documents: list[dict[str, Any]]
) -> list[str]:
    errors = []

    required_fields = [
        "file",
        "title",
        "type",
    ]

    seen_files = set()

    for index, document in enumerate(documents):
        prefix = f"Document[{index}]"

        for field in required_fields:
            if not document.get(field):
                errors.append(
                    f"{prefix}: missing required field '{field}'"
                )

        file_name = document.get("file")

        if file_name in seen_files:
            errors.append(
                f"{prefix}: duplicate file '{file_name}'"
            )

        seen_files.add(file_name)

        date_value = document.get("date")

        if date_value:
            try:
                datetime.strptime(
                    date_value,
                    "%Y-%m-%d"
                )
            except ValueError:
                errors.append(
                    f"{prefix}: invalid date '{date_value}'"
                )

    return errors


def validate_usage(
    usage: list[dict[str, Any]]
) -> list[str]:
    errors = []

    seen_months = set()

    for index, record in enumerate(usage):
        prefix = f"Usage[{index}]"

        month = record.get("month")

        if not month:
            errors.append(
                f"{prefix}: missing month"
            )
        else:
            try:
                datetime.strptime(
                    month,
                    "%Y-%m"
                )
            except ValueError:
                errors.append(
                    f"{prefix}: invalid month '{month}'"
                )

        if month in seen_months:
            errors.append(
                f"{prefix}: duplicate month '{month}'"
            )

        seen_months.add(month)

        flight_hours = record.get("flight_hours")
        missions = record.get("missions")

        if not isinstance(
            flight_hours,
            (int, float)
        ):
            errors.append(
                f"{prefix}: flight_hours must be numeric"
            )
        elif flight_hours < 0:
            errors.append(
                f"{prefix}: flight_hours cannot be negative"
            )

        if not isinstance(
            missions,
            (int, float)
        ):
            errors.append(
                f"{prefix}: missions must be numeric"
            )
        elif missions < 0:
            errors.append(
                f"{prefix}: missions cannot be negative"
            )

    return errors