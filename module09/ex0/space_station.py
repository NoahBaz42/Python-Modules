from pydantic import BaseModel, Field, ValidationError  # type: ignore
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, le=20)  # ge(greater than), le(less or equal)
    power_level: float = Field(ge=0, le=100)  # percent | ge(greater or equal)
    oxygen_level: float = Field(ge=0, le=100)  # percent | ge(greater or equal)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(max_length=200, default=None)


def main() -> None:
    print("\nSpace Station Data Validation")
    print("=========================================")
    print("Valid station created:")

    try:
        valid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
            notes="all systems up and running."
        )
        print(f"ID: {valid_station.station_id}")
        print(f"Name: {valid_station.name}")
        print(f"Crew: {valid_station.crew_size} people")
        print(f"Power: {valid_station.power_level}%")
        print(f"Oxygen: {valid_station.oxygen_level}%")
        print("Last maintenance: "
              f"{valid_station.last_maintenance.strftime('%d %b %Y, %H:%M')}")
        print("Status: "
              f"{'Operational' if valid_station.is_operational else 'Offline'}")
        print(f"{valid_station.notes}")
    except ValidationError as e:
        print(f"ValidationError: {e}\n")
    print("\n=========================================")


    print(f"Expected validation error:")
    try:
        fail_station = SpaceStation(
            station_id= "DSS-42",
            name="Yellow Submarine",
            crew_size=40,
            power_level=93.0,
            oxygen_level=85.5,
            last_maintenance=datetime.now(),
            notes="",
        )
        print(f"ID: {valid_station.station_id}")
        print(f"Name: {valid_station.name}")
        print(f"Crew: {valid_station.crew_size} people")
        print(f"Power: {valid_station.power_level}%")
        print(f"Oxygen: {valid_station.oxygen_level}%")
        print("Last maintenance: "
              f"{valid_station.last_maintenance.strftime('%d %b %Y, %H:%M')}")
        print("Status: "
              f"{'Operational' if valid_station.is_operational else 'Offline'}")
        print(f"{valid_station.notes}")
    except ValidationError as e:
        print("ValidationError:", e)


if __name__ == "__main__":
    main()
