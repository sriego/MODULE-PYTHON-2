#!/usr/bin/env python3
"""
Alien Contact Validation System

Defines a structured model for logging and validating alien contact
reports using Pydantic. Includes field validation and custom business
rules based on contact type, verification status, and signal strength.
"""

from datetime import datetime
from typing import Optional
from enum import Enum


try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except ImportError:
    print("Error. Pydantic is not install\n")
    print("Inside a venv")
    print("pip install pydantic")
    exit()


class ContactType(Enum):
    """Enumeration of possible alien contact methods."""
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """
    Represents an alien contact report.

    Validates:
    - Contact ID format
    - Signal strength and duration limits
    - Witness count requirements
    - Conditional rules based on contact type
    """
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., gt=0, le=1440)
    witness_count: int = Field(..., gt=0, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate_rules(self) -> 'AlienContact':
        """
        Applies cross-field validation rules:

        - ID must start with 'AC'
        - Physical contact must be verified
        - Telepathic contact requires ≥ 3 witnesses
        - Strong signals (>7.0) must include a message
        """
        if self.contact_id[:2] != "AC":
            raise ValueError("Contact ID must start with 'AC' (Alien Contact)")

        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at least "
                             "3 witnesses")

        if self.signal_strength > 7 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def main():
    """
    Demonstrates valid and invalid alien contact reports
    and displays validation results.
    """
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    try:
        ac = AlienContact(contact_id="AC_2024_001",
                          timestamp=datetime(2025, 1, 27),
                          location="Area 51, Nevada",
                          contact_type=ContactType.RADIO,
                          signal_strength=8.5,
                          duration_minutes=45,
                          witness_count=5,
                          message_received='Greetings from Zeta Reticuli')
        print(f"ID: {ac.contact_id}")
        print(f"Type: {ac.contact_type.value}")
        print(f"Location: {ac.location}")
        print(f"Signal: {ac.signal_strength}/10")
        print(f"Duration: {ac.duration_minutes} minutes")
        print(f"Witnesses: {ac.witness_count}")
        msg = (ac.message_received if ac.message_received is not None
               else "No message")
        print(f"Message: {msg}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])

    print("\n======================================")
    print("Expected validation error:")
    try:
        ac = AlienContact(contact_id="AC_2024_001",
                          timestamp=datetime(2025, 1, 27),
                          location="Area 51, Nevada",
                          contact_type=ContactType.TELEPATHIC,
                          signal_strength=8.5,
                          duration_minutes=45,
                          witness_count=2,
                          message_received='Greetings from Zeta Reticuli')
        print(f"ID: {ac.contact_id}")
        print(f"Type: {ac.contact_type.value}")
        print(f"Location: {ac.location}")
        print(f"Signal: {ac.signal_strength}/10")
        print(f"Duration: {ac.duration_minutes} minutes")
        print(f"Witnesses: {ac.witness_count}")
        msg = (ac.message_received if ac.message_received is not None
               else "No message")
        print(f"Message: {msg}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
