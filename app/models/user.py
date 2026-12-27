from dataclasses import dataclass, asdict


@dataclass
class User:
    user_id: str
    name: str
    email: str
    role: str = "Student"
    active_loans: int = 0

    def to_dict(self):
        return asdict(self)
