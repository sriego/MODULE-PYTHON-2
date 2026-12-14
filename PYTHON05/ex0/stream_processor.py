#!/usr/bin/env python3
"""
Data Processor Foundation Module

This module demonstrates the use of abstract base classes, polymorphism,
and data validation through a unified processing interface. Different
types of data (numeric, text, and log entries) are processed using
specialized processors that share a common contract.
"""

from typing import Any, Dict
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """
    Abstract base class that defines a common interface for
    all data processors.
    """

    @abstractmethod
    def process(self, data: Any) -> str:
        """
        Process the given data and return a formatted result.

        Args:
            data (Any): Input data to be processed.

        Returns:
            str: Result of the processing operation.
        """
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """
        Validate whether the input data is compatible with the processor.

        Args:
            data (Any): Input data to validate.

        Returns:
            bool: True if data is valid, False otherwise.
        """
        pass

    def format_output(self, result: str) -> str:
        """
        Format the output result in a standardized way.

        Args:
            result (str): Processing result.

        Returns:
            str: Formatted output string.
        """
        return "Output: " + result


class NumericProcessor(DataProcessor):
    """
    Processor for numeric collections.
    """

    def process(self, data: Any) -> str:
        """
        Calculate total count, sum, and average of numeric data.

        Args:
            data (Any): Collection of numeric values.

        Returns:
            str: Summary of numeric processing.
        """
        if self.validate(data):
            total = len(data)
            sum_number = sum(data)
            result = f"Processed {total} numeric values, sum={sum_number}, "
            result += f"avg={sum_number/total:-.2f}"
            return result
        return "Data can't be processed"

    def validate(self, data: Any) -> bool:
        """
        Validate that all elements in data are integers.

        Args:
            data (Any): Data to validate.

        Returns:
            bool: True if data is numeric, False otherwise.
        """
        if data.__class__ == int:
            return True
        for item in data:
            if item.__class__ != int:
                return False
        return True

    def format_output(self, result: str) -> str:
        """
        Format numeric processing output.

        Args:
            result (str): Processing result.

        Returns:
            str: Formatted output.
        """
        return super().format_output(result)


class TextProcessor(DataProcessor):
    """
    Processor for textual data.
    """

    def process(self, data: Any) -> str:
        """
        Analyze text data and count characters and words.

        Args:
            data (Any): Text string to process.

        Returns:
            str: Text analysis summary.
        """
        if self.validate(data):
            words = len(data.split(" "))
            chars = len(data)
            return f"Processed text: {chars} characters, {words} words"
        return "Data can't be processed"

    def validate(self, data: Any) -> bool:
        """
        Validate that the input data is a string.

        Args:
            data (Any): Data to validate.

        Returns:
            bool: True if data is text, False otherwise.
        """
        return data.__class__ == str

    def format_output(self, result: str) -> str:
        """
        Format text processing output.

        Args:
            result (str): Processing result.

        Returns:
            str: Formatted output.
        """
        return super().format_output(result)


class LogProcessor(DataProcessor):
    """
    Processor for log message strings.
    """

    def process(self, data: Any) -> str:
        """
        Interpret log entries and classify log levels.

        Args:
            data (Any): Log entry string.

        Returns:
            str: Interpreted log information.
        """
        if self.validate(data):
            info = data.split(":")
            try:
                categories = {"ERROR": "[ALERT]", "INFO": "[INFO]"}
                result = f"{categories[info[0]]} {info[0]} "
                result += f"level detected:{info[1]}"
                return result
            except KeyError:
                return "Entry not registred"
        return "Data can't be processed"

    def validate(self, data: Any) -> bool:
        """
        Validate that the input data is a log string.

        Args:
            data (Any): Data to validate.

        Returns:
            bool: True if valid log entry, False otherwise.
        """
        return data.__class__ == str

    def format_output(self, result: str) -> str:
        """
        Format log processing output.

        Args:
            result (str): Processing result.

        Returns:
            str: Formatted output.
        """
        return super().format_output(result)


def proccess_multiple(process_data: Dict[DataProcessor, Any]) -> None:
    """
    Process multiple data inputs using different processors polymorphically.

    Args:
        process_data (Dict[DataProcessor, Any]): Mapping of processors to data.
    """
    i = 1
    for processor, data in process_data.items():
        if processor.validate(data):
            result = processor.process(data)
            print(f"Result {i}: {processor.format_output(result)[8:]}")
        i += 1


if __name__ == "__main__":
    """
    Demonstration of the Data Processor Foundation system.
    """
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    print("Initializing Numeric Processor...")
    numeric = NumericProcessor()
    data = [1, 2, 3, 4, 5]
    print(f"Processing data: {data}")
    result = numeric.process(data)
    if numeric.validate(data):
        print("Validation: Numeric data verified")
    else:
        print("Validation: ERROR. Data is not numeric")
    print(numeric.format_output(result))

    print("\nInitializing Text Processor...")
    text = TextProcessor()
    data = "Hello Nexus World"
    print(f'Processing data: "{data}"')
    result = text.process(data)
    if text.validate(data):
        print("Validation: Text data verified")
    else:
        print("Validation: ERROR. Data is not text")
    print(text.format_output(result))

    print("\nInitializing Log Processor...")
    log = LogProcessor()
    data = "ERROR: Connection timeout"
    print(f'Processing data: "{data}"')
    result = log.process(data)
    if log.validate(data):
        print("Validation: Log entry verified")
    else:
        print("Validation: ERROR. Entry is not valid")
    print(log.format_output(result))

    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    proccess_multiple({
        numeric: [1, 2, 3],
        text: "Hello World!",
        log: "INFO: System ready"
    })

    print("\nFoundation systems online. Nexus ready for advanced streams.")
