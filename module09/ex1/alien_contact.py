#!/usr/bin/env python3
from enum import Enum
from typing import Optional
from datetime import datetime
from pydantic import (  # type: ignore
    BaseModel,
    Field,
    model_validator,
    ValidationError)


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    location: str = Field(min_length=3, max_length=100)
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    is_verified: bool = False
    contact_type: ContactType
    timestamp: datetime
    message_received: Optional[str] = Field(max_length=500, default=None)

    @model_validator(mode='after')
    def validator(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError(
                "Contact ID must start with \"AC\" (Alien Contact)")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError(
                "Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC and
                self.witness_count < 3):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages")
        return self


def main() -> None:
    print("\nAlien Contact Log Validation")
    print("=========================================")
    print("Valid contact report:")
    try:
        contact = AlienContact(
            contact_id="AC_2020_001",
            contact_type=ContactType.RADIO,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
            timestamp=datetime.now(),
            is_verified=True
        )
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        print(
            f"Message: '{contact.message_received}'"
            if contact.message_received
            else "Message: None"
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))
    print("\n=========================================")

    print("Expected validation error:")
    try:
        contact = AlienContact(
            contact_id="AC_2020_042",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received="Greetings from Zeta Reticuli",
            is_verified=True
        )
    except ValidationError as e:
        print(e.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
    print()
