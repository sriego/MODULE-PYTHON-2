#!/usr/bin/env python3
"""
Space Station Data Validation System

Defines a Pydantic model to validate space station operational data,
including crew size, power levels, oxygen levels, and maintenance records.
"""

from datetime import datetime
from typing import Optional


try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError:
    print("Error. Pydantic is not install\n")
    print("Inside a venv")
    print("pip install pydantic")
    exit()


class SpaceStation(BaseModel):
    """
    Represents a space station status report.

    Validates:
    - Station ID and name length
    - Crew size limits (1–20)
    - Power and oxygen levels (0–100%)
    - Maintenance timestamp
    - Optional notes field
    """
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    """
    Demonstrates creation of a valid station record
    and triggers a validation error with invalid data.
    """
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    try:
        station = SpaceStation(station_id="ISS001",
                               name="International Space Station",
                               crew_size=6,
                               power_level=85.5,
                               oxygen_level=92.3,
                               last_maintenance=datetime(2025, 1, 27))
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        status = "Operational" if station.is_operational else "Non-operational"
        print(f"Status: {status}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])

    print("\n========================================")
    print("Expected validation error:")
    try:
        station = SpaceStation(station_id="ISS001",
                               name="International Space Station",
                               crew_size=23,
                               power_level=85.5,
                               oxygen_level=92.3,
                               last_maintenance=datetime(2025, 1, 27))
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        status = "Operational" if station.is_operational else "Non-operational"
        print(f"Status: {status}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
