#!/usr/bin/env python3
import typing
import random

players: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
actions: list[str] = ["run", "eat", "sleep", "grab",
                      "move", "climb", "swim", "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
        events: list[tuple[str, str]]) -> typing.Generator[tuple[str, str],
                                                           None, None]:

    while events:
        remove: tuple[str, str] = random.choice(events)
        events.remove(remove)
        yield remove


def ft_data_stream() -> None:
    print("=== Game Data Stream Processor ===")
    events = gen_event()

    for i in range(0, 1000):
        event: tuple[str, str] = next(events)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    event_list: list[tuple[str, str]] = []
    for i in range(0, 10):
        event_list.append(next(events))

    print(f"Built list of 10 events: {event_list}")
    consume_ev = consume_event(event_list)
    for event in consume_ev:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    ft_data_stream()
