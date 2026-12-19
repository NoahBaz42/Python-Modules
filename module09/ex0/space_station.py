#!/usr/bin/env python3
from pydantic import BaseModel, Field, ValidationError  # type: ignore
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(max_length=200, default=None)


def main() -> None:
    print("\nSpace Station Data Validation")
    print("=========================================")
    print("Valid station created:")

    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
        )
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print("Status: "
              f"{'Operational' if station.is_operational else 'Offline'}")
    except ValidationError as e:
        print(e.errors()[0]["msg"])
    print("\n=========================================")

    print("Expected validation error:")
    try:
        f_station = SpaceStation(
            station_id="DSS-42",
            name="Yellow Submarine",
            crew_size=40,
            power_level=93.0,
            oxygen_level=85.5,
            last_maintenance=datetime.now(),
            notes="hello",
        )
        print(f"ID: {f_station.station_id}")
        print(f"Name: {f_station.name}")
        print(f"Crew: {f_station.crew_size} people")
        print(f"Power: {f_station.power_level}%")
        print(f"Oxygen: {f_station.oxygen_level}%")
        print("Status: "
              f"{'Operational' if f_station.is_operational else 'Offline'}")
        print(f"{f_station.notes}")
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
