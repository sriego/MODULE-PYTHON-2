#!/usr/bin/env python3
"""
Polymorphic Stream Processing System

This module implements a polymorphic data stream processing framework
using abstract base classes. Different stream types (sensor data,
financial transactions, and system events) share a common interface
while providing specialized processing, filtering, and statistics.
"""

from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    """
    Abstract base class for all data streams.
    """

    def __init__(self, stream_id: str) -> None:
        """
        Initialize a data stream with a unique identifier.

        Args:
            stream_id (str): Unique stream identifier.
        """
        self.stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """
        Process a batch of data items.

        Args:
            data_batch (List[Any]): Batch of data elements.

        Returns:
            str: Summary of the processing result.
        """
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str]) -> List[Any]:
        """
        Filter data based on optional criteria.

        Args:
            data_batch (List[Any]): Batch of data elements.
            criteria (Optional[str]): Filtering criteria.

        Returns:
            List[Any]: Filtered data.
        """
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """
        Retrieve basic stream statistics.

        Returns:
            Dict[str, Union[str, int, float]]: Stream metadata.
        """
        return {"id": self.stream_id, "type": "DataStream"}


class SensorStream(DataStream):
    """
    Stream processor for environmental sensor data.
    """

    def __init__(self, stream_id: str) -> None:
        """
        Initialize a sensor data stream.

        Args:
            stream_id (str): Unique stream identifier.
        """
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        """
        Process sensor readings and compute average temperature if present.

        Args:
            data_batch (List[Any]): Sensor data entries.

        Returns:
            str: Sensor analysis summary.
        """
        length = len(data_batch)
        temp = 0
        count = 0
        for data in data_batch:
            info = data.split(":")
            if info[0] == "temp":
                temp += float(info[1])
                count += 1
        if count == 0:
            return f"{length} readings processed"
        else:
            return f"{length} readings processed, avg temp: {temp/count}°C"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str]) -> List[Any]:
        """
        Filter sensor data for critical environmental values.

        Args:
            data_batch (List[Any]): Sensor data entries.
            criteria (Optional[str]): Filtering criteria.

        Returns:
            List[Any]: Critical sensor readings.
        """
        if criteria != "high_priority":
            return data_batch

        critical = []
        for element in data_batch:
            if not isinstance(element, str):
                continue
            info = element.split(":")
            try:
                if info[0] == "temp" and not (18 < float(info[1]) < 27):
                    critical += [element]
                elif info[0] == "humidity" and not (30 < float(info[1]) < 70):
                    critical += [element]
                elif info[0] == "pressure":
                    if not (980 < float(info[1]) < 1050):
                        critical += [element]
            except ValueError:
                continue
        return critical

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """
        Retrieve sensor stream metadata.

        Returns:
            Dict[str, Union[str, int, float]]: Stream statistics.
        """
        return {"id": self.stream_id, "type": "Environmental Data"}


class TransactionStream(DataStream):
    """
    Stream processor for financial transaction data.
    """

    def __init__(self, stream_id: str) -> None:
        """
        Initialize a transaction data stream.

        Args:
            stream_id (str): Unique stream identifier.
        """
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        """
        Process buy and sell transactions to compute net flow.

        Args:
            data_batch (List[Any]): Transaction records.

        Returns:
            str: Transaction analysis summary.
        """
        length = len(data_batch)
        units = 0
        for data in data_batch:
            info = data.split(":")
            if info[0] == "buy":
                units += int(info[1])
            elif info[0] == "sell":
                units -= int(info[1])
        sign = "+" if units >= 0 else "-"
        if units != 0:
            return f"{length} operations, net flow: {sign}{units} units"
        else:
            return f"{length} operations"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str]) -> List[Any]:
        """
        Filter large financial transactions.

        Args:
            data_batch (List[Any]): Transaction records.
            criteria (Optional[str]): Filtering criteria.

        Returns:
            List[Any]: High-value transactions.
        """
        if criteria != "high_priority":
            return data_batch

        critical = []
        for element in data_batch:
            if not isinstance(element, str):
                continue
            info = element.split(":")
            try:
                if int(info[1]) >= 100:
                    critical += [element]
            except ValueError:
                continue
        return critical

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """
        Retrieve transaction stream metadata.

        Returns:
            Dict[str, Union[str, int, float]]: Stream statistics.
        """
        return {"id": self.stream_id, "type": "Financial Data"}


class EventStream(DataStream):
    """
    Stream processor for system event data.
    """

    def __init__(self, stream_id: str) -> None:
        """
        Initialize an event data stream.

        Args:
            stream_id (str): Unique stream identifier.
        """
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[Any]) -> str:
        """
        Process system events and detect errors.

        Args:
            data_batch (List[Any]): Event records.

        Returns:
            str: Event analysis summary.
        """
        length = len(data_batch)
        error = 0
        for data in data_batch:
            if data == "error":
                error += 1
        if error != 0:
            return f"{length} events, {error} error detected"
        else:
            return f"{length} events"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str]) -> List[Any]:
        """
        Filter error events from the batch.

        Args:
            data_batch (List[Any]): Event records.
            criteria (Optional[str]): Filtering criteria.

        Returns:
            List[Any]: Error events.
        """
        if criteria != "high_priority":
            return data_batch

        return [elem for elem in data_batch if elem == "error"]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """
        Retrieve event stream metadata.

        Returns:
            Dict[str, Union[str, int, float]]: Stream statistics.
        """
        return {"id": self.stream_id, "type": "System Events"}


class StreamProcessor:
    """
    Central processor that manages and coordinates multiple data streams.
    """

    def __init__(self) -> None:
        """
        Initialize the stream processor.
        """
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        """
        Register a new data stream.

        Args:
            stream (DataStream): Stream to add.
        """
        self.streams += [stream]

    def process_batch(self, data_batch: Dict[str, List[Any]]) -> None:
        """
        Process batches of data for all registered streams.

        Args:
            data_batch (Dict[str, List[Any]]): Stream ID to data mapping.
        """
        for stream in self.streams:
            for id, data in data_batch.items():
                if id == stream.stream_id:
                    if isinstance(stream, SensorStream):
                        print("- Sensor data: " +
                              stream.process_batch(data))
                    elif isinstance(stream, TransactionStream):
                        print("- Transaction data: " +
                              stream.process_batch(data) + " processed")
                    elif isinstance(stream, EventStream):
                        print("- Event data: " +
                              stream.process_batch(data) + " processed")
                    break

    def filter(self, data_batch: Dict[str, List[Any]]) -> str:
        """
        Apply high-priority filtering across all streams.

        Args:
            data_batch (Dict[str, List[Any]]): Stream ID to data mapping.

        Returns:
            str: Summary of filtered critical data.
        """
        output = ""
        for stream in self.streams:
            for id, data in data_batch.items():
                if id == stream.stream_id:
                    total = len(stream.filter_data(data, "high_priority"))
                    if isinstance(stream, SensorStream) and total != 0:
                        output += f"{total} critical sensor alerts, "
                    elif isinstance(stream, TransactionStream) and total != 0:
                        output += f"{total} large transaction, "
                    elif isinstance(stream, EventStream) and total != 0:
                        output += f"{total} error alerts, "
                    break
        return output[:-2]


if __name__ == "__main__":
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    print("Initializing Sensor Stream...")
    sensor = SensorStream("SENSOR_001")
    print(f"Stream ID: {sensor.get_stats()["id"]}, "
          f"Type: {sensor.get_stats()["type"]}")
    batch = ["temp:22.5", "humidity:65", "pressure:1013"]
    print(f"Processing sensor batch: {batch}")
    print("Sensor analysis: " + sensor.process_batch(batch))

    print("\nInitializing Transaction Stream...")
    transaction = TransactionStream("TRANS_001")
    print(f"Stream ID: {transaction.get_stats()["id"]}, "
          f"Type: {transaction.get_stats()["type"]}")
    batch = ["buy:100", "sell:150", "buy:75"]
    print(f"Processing transaction batch: {batch}")
    print("Trasaction analysis: " + transaction.process_batch(batch))

    print("\nInitializing Event Stream...")
    event = EventStream("EVENT_001")
    print(f"Stream ID: {event.get_stats()["id"]}, "
          f"Type: {event.get_stats()["type"]}")
    batch = ["login", "error", "logout"]
    print(f"Processing event batch: {batch}")
    print("Event analysis: " + event.process_batch(batch))

    processor = StreamProcessor()
    processor.add_stream(sensor)
    processor.add_stream(transaction)
    processor.add_stream(event)

    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")
    data = {"SENSOR_001": ["humidity:28", "pressure:1051"],
            "TRANS_001": ["buy:25", "sell:100", "buy:25", "buy:50"],
            "EVENT_001": ["login", "logout", "login"]}
    print("Batch 1 Results:")
    processor.process_batch(data)
    print("\nStream filtering active: High-priority data only")
    print("Filtered results: " + processor.filter(data) + "\n")

    print("All streams processed successfully. Nexus throughput optimal.")
