from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.items: list[str] = []
        self.total: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.items:
            raise IndexError("No data to output")
        rank = self.total
        self.total += 1
        return (rank, self.items.pop(0))


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(x, (int, float)) and not isinstance(x, bool)
                       for x in data)
        return isinstance(data, (int, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        else:
            if isinstance(data, list):
                for item in data:
                    self.items.append(str(item))
            else:
                self.items.append(str(data))
            return


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(items, str) for items in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        else:
            if isinstance(data, list):
                for item in data:
                    self.items.append(item)
            else:
                self.items.append(data)
            return


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not isinstance(data, list) and not isinstance(data, dict):
            return False
        if isinstance(data, list):
            for values in data:
                if "log_level" not in values or "log_message" not in values:
                    return False
                for key, value in values.items():
                    if not isinstance(key, str) or not isinstance(value, str):
                        return False
            return True
        if isinstance(data, dict):
            if "log_level" not in data or "log_message" not in data:
                return False
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
            return True

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        else:
            if isinstance(data, list):
                for value in data:
                    self.items.append(f"{value['log_level']}: "
                                      f"{value['log_message']}")
            else:
                self.items.append(f"{data['log_level']}: "
                                  f"{data['log_message']}")
            return


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")

    nbr = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    print("Testing Numeric Processor...")
    print(f" Trying to validate input '42': {nbr.validate(42)}")
    print(f" Trying to validate input 'Hello': {nbr.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior "
          "validation:")
    try:
        nbr.ingest("foo")
    except Exception as e:
        print(f" Got exception: {e}")

    print(" Processing data: [1, 2, 3, 4, 5]")
    nbr.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for i in range(3):
        print(f" Numeric value {i}: {nbr.output()[1]}")
    print()

    print("Testing Text Processor...")
    print(f" Trying to validate input '42': {text.validate(42)}")
    print(" Processing data: ['Hello', 'Nexus', 'World']")
    text.ingest(['Hello', 'Nexus', 'World'])
    print(" Extracting 1 value...")
    print(f" Test value 0: {text.output()[1]}")
    print()

    print("Testing Log Processor...")
    print(f" Trying to validate input 'Hello': {log.validate('Hello')}")
    print(" Processing data:  [{'log_level': 'NOTICE', 'log_message': "
          "'Connection to server'}, "
          "{'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]")
    log.ingest([{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
               {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}])
    print(" Exctracting 2 values...")
    for i in range(2):
        print(f" Log entry {i}: {log.output()[1]}")


if __name__ == "__main__":
    main()
