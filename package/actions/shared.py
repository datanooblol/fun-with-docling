from dataclasses import dataclass, field

@dataclass
class Shared:
    user_input: str = ""
    session_input: list = field(default_factory=list)