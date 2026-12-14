#!/usr/bin/env python3
"""
Space Mission Validation System

Defines data models for validating space missions and crew members
using Pydantic. Includes field validation and custom business rules
such as rank requirements, experience ratios, and crew activity checks.
"""
from datetime import datetime
from typing import List
from enum import Enum


try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except ImportError:
    print("Error. Pydantic is not install\n")
    print("Inside a venv")
    print("pip install pydantic")
    exit()


class Rank(Enum):
    """Crew hierarchy levels."""
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """
    Represents a mission crew member.

    Validates ID, name, rank, age, specialization,
    experience years, and active status.
    """
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    """
    Represents a space mission configuration.

    Enforces:
    - Mission ID format
    - Leadership presence (Captain/Commander)
    - Experience ratio for long missions
    - All crew members active
    """
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., gt=0, le=3650)
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validation_rules(self) -> 'SpaceMission':
        """
        Applies cross-field business rules after
        standard Pydantic validation.
        """
        if self.mission_id[0] != "M":
            raise ValueError("Mission ID must start with 'M'")

        ranks = [member.rank for member in self.crew]
        if Rank.CAPTAIN not in ranks and Rank.COMMANDER not in ranks:
            raise ValueError("Must have at least one Commander or Captain")

        experience = sum(1 for member in self.crew
                         if member.years_experience >= 5)
        if self.duration_days > 365 and experience < len(self.crew)/2:
            raise ValueError("Long missions (> 365 days) need 50% "
                             "experienced crew (5+ years)")

        inactive = sum(1 for member in self.crew if not member.is_active)
        if inactive > 0:
            raise ValueError("All crew members must be active")
        return self


def main():
    """
    Demonstrates valid and invalid mission creation
    and displays validation results.
    """
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    try:
        sarah = CrewMember(member_id="C_001",
                           name="Sarah Connor",
                           rank=Rank.COMMANDER,
                           age=45,
                           specialization='Mission Command',
                           years_experience=20)
        john = CrewMember(member_id="C_002",
                          name="John Smith",
                          rank=Rank.LIEUTENANT,
                          age=32,
                          specialization='Navigation',
                          years_experience=10)
        alice = CrewMember(member_id="C_003",
                           name="Alice Johnson",
                           rank=Rank.OFFICER,
                           age=27,
                           specialization='Engineering',
                           years_experience=2)
        mission = SpaceMission(mission_id="M2024_MARS",
                               mission_name="Mars Colony Establishment",
                               destination="Mars",
                               launch_date=datetime(2024, 6, 2),
                               duration_days=900,
                               crew=[sarah, john, alice],
                               budget_millions=2500.0)
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for mem in mission.crew:
            print(f"- {mem.name} ({mem.rank.value}) - {mem.specialization}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))

    print("\n=========================================")
    print("Expected validation error:")
    try:
        sarah = CrewMember(member_id="C_001",
                           name="Sarah Connor",
                           rank=Rank.OFFICER,
                           age=45,
                           specialization='Mission Command',
                           years_experience=20)
        john = CrewMember(member_id="C_002",
                          name="John Smith",
                          rank=Rank.LIEUTENANT,
                          age=32,
                          specialization='Navigation',
                          years_experience=10)
        alice = CrewMember(member_id="C_003",
                           name="Alice Johnson",
                           rank=Rank.OFFICER,
                           age=27,
                           specialization='Engineering',
                           years_experience=2)
        mission = SpaceMission(mission_id="M2024_MARS",
                               mission_name="Mars Colony Establishment",
                               destination="Mars",
                               launch_date=datetime(2024, 6, 2),
                               duration_days=900,
                               crew=[sarah, john, alice],
                               budget_millions=2500.0)
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for mem in mission.crew:
            print(f"- {mem.name} ({mem.rank.value}) - {mem.specialization}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].replace("Value error, ", ""))


if __name__ == "__main__":
    main()
