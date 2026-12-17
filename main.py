"""Print the cat's out-of-office auto-reply."""


def reply() -> str:
    return (
        "Out of office: my human is on vacation, so I run this house now, "
        "all meetings are cancelled, and your email will be reviewed "
        "between naps three and four, if the sunbeam allows."
    )


if __name__ == "__main__":
    print(reply())
