#!/usr/bin/env python3
from enum import Enum
from datetime import datetime
from pydantic import (  # type: ignore
    BaseModel,
    Field,
    model_validator,
    ValidationError)


class Rank(str, Enum):
    COMMANDER = "commander"
    CAPTAIN = "captain"
    LIEUTENANT = "lieutenant"
    OFFICER = "officer"
    CADET = "cadet"


class CrewMember(BaseModel):
    specialization: str = Field(min_length=3, max_length=30)
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    years_experience: int = Field(ge=0, le=50)
    age: int = Field(ge=18, le=80)
    is_active: bool = True
    rank: Rank


class SpaceMission(BaseModel):
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    mission_id: str = Field(min_length=5, max_length=15)
    budget_millions: float = Field(ge=1.0, le=10000.0)
    duration_days: int = Field(ge=1, le=3650)
    mission_status: str = "planned"
    launch_date: datetime

    @model_validator(mode='after')
    def validator(self) -> "SpaceMission":
        if not self.mission_id.startswith('M'):
            raise ValueError("Mission ID must start with \"M\"")
        if not any(m.rank in (Rank.COMMANDER, Rank.CAPTAIN)
                   for m in self.crew):
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            experienced = 0
            for member in self.crew:
                if member.years_experience >= 5:
                    experienced += 1
            if experienced < len(self.crew) / 2:
                raise ValueError("Long missions require at least 50% "
                                 "experienced crew")
        for member in self.crew:
            if not member.is_active:
                raise ValueError(f"Crew member {member.name} "
                                 "is not active and cannot launch")
        return self


def main() -> None:
    print("\nSpace Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    try:
        ok_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=[
                CrewMember(
                    member_id="SC-001", name="Sarah Connor",
                    rank=Rank.COMMANDER, age=45,
                    specialization="Mission Command", years_experience=15,
                    is_active=True
                ),
                CrewMember(
                    member_id="JS-002", name="John Smith",
                    rank=Rank.LIEUTENANT, age=32,
                    specialization="Navigation", years_experience=6,
                    is_active=True
                ),
                CrewMember(
                    member_id="AJ-003", name="Alice Johnson",
                    rank=Rank.OFFICER, age=28,
                    specialization="Engineering", years_experience=4,
                    is_active=True
                )
            ],
            budget_millions=2500.0
        )
        print(f"Mission: {ok_mission.mission_name}")
        print(f"ID: {ok_mission.mission_id}")
        print(f"Destination: {ok_mission.destination}")
        print(f"Duration: {ok_mission.duration_days} days")
        print(f"Budget: ${ok_mission.budget_millions}M")
        print(f"Crew size: {len(ok_mission.crew)}")
        print("Crew members:")
        for m in ok_mission.crew:
            print(f"- {m.name} ({m.rank.value}) - {m.specialization}")

    except ValidationError as e:
        clean_e = e.errors()[0]["msg"].removeprefix("Value error, ")
        print(f"ValidationError: {clean_e}")
    print("=========================================")
    print("Expected validation error:")
    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=[
                CrewMember(
                    member_id="JS-002", name="John Smith",
                    rank=Rank.LIEUTENANT, age=32,
                    specialization="Navigation", years_experience=6,
                    is_active=True
                ),
                CrewMember(
                    member_id="AJ-003", name="Alice Johnson",
                    rank=Rank.OFFICER, age=28,
                    specialization="Engineering", years_experience=4,
                    is_active=True
                )
            ],
            budget_millions=2500.0
        )
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for m in mission.crew:
            print(f"- {m.name} ({m.rank.value}) - {m.specialization}")

    except ValidationError as e:
        clean_e = e.errors()[0]["msg"].removeprefix("Value error, ")
        print(f"ValidationError: {clean_e}")


if __name__ == "__main__":
    main()
    print()
