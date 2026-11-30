class Course:
    """Course class: Course entity in the class diagram."""

    def __init__(self, code: str, name: str, credit: int):
        self.code = code
        self.name = name
        self.credit = credit

    def __str__(self) -> str:
        return f"{self.code} - {self.name} ({self.credit} credits)"
