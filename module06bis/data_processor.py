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
        return (self.total - len(self.items), self.items.pop(0))


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(items, (int, float)) for items in data)
        return isinstance(data, (int, float))

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self.items.append(str(item))
                self.total += 1
        else:
            self.items.append(str(data))
            self.total += 1


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(items, str) for items in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for item in data:
                self.items.append(item)
                self.total += 1
        else:
            self.items.append(data)
            self.total += 1


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not isinstance(data, (dict, list[dict])):
            return False
        if "log_level" not in data or "log_message" not in data:
            return False
        return all(isinstance(key, str) and isinstance(values, str) for key, values in data.items())
        

    def ingest(self, data: dict | list[dict]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        def log_print(data: dict | list[dict]) -> dict | list[dict]:
            if isinstance(dict)
                return () 
    
def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")

    print("Testing Numeric Processor...")
    num = NumericProcessor()
    print(f" Trying to validate input '42': {num.validate(42)}")
    print(f" Trying to validate input 'Hello': {num.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior "
          "validation:")

if __name__ == "__main__":
    main()