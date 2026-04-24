import typing
import random


def gen_event() -> typing.Generator[typing.Tuple[str, str], None, None]:
    players = ["Alice", "Bob", "Charlie", "Dylan"]
    actions = ["run", "eat", "sleep", "grab", "swim"]

    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
    lst: list,
) -> typing.Generator[typing.Tuple[str, str], None, None]:
    while lst:
        element = random.choice(lst)
        lst.remove(element)
        yield element


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    event_gen = gen_event()

    for i in range(1000):
        name, action = next(event_gen)
        print(f"Event {i}: Player {name} did action {action}")

    lst = []
    for _ in range(10):
        lst.append(next(event_gen))

    print(f"Built list of 10 events: {lst}")

    for event in consume_event(lst):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {lst}")
