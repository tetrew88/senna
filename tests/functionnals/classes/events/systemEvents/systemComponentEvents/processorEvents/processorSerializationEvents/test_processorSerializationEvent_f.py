"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *

class Test_processorSerializationEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorSerializationEvent

            attribute:
                processorSerializationEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorSerializationEvent(self, readOnly: bool = False):
        return ProcessorSerializationEvent(
            id=1,
            serializationFormat="json",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorSerializationEvent",
            event="processor serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.processorSerializationEvent = self.build_processorSerializationEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorSerializationEvent.set_target_from_instance(source) == True
        assert self.processorSerializationEvent.targetId == 55
        assert self.processorSerializationEvent.targetClassUuid == source.uuid
        assert self.processorSerializationEvent.targetComponentName == source.componentName
        assert self.processorSerializationEvent.targetComponentType == source.componentType
        assert self.processorSerializationEvent.targetSystemId == source.systemId
        assert self.processorSerializationEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorSerializationEvent.treat() == True
        assert self.processorSerializationEvent.processed == True
        assert self.processorSerializationEvent.untreat() == True
        assert self.processorSerializationEvent.processed == False

        assert self.processorSerializationEvent.lock() == True
        assert self.processorSerializationEvent.set_target_from_instance(source) == False
        assert self.processorSerializationEvent.update({"targetId": 1}) == False
        assert self.processorSerializationEvent.unlock() == True
        assert self.processorSerializationEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorSerializationEvent
        except ProcessorSerializationEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.processorSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise self.processorSerializationEvent
        with self.assertRaises(ClassEvent):
            raise self.processorSerializationEvent
        with self.assertRaises(Event):
            raise self.processorSerializationEvent
        with self.assertRaises(Exception):
            raise self.processorSerializationEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorSerializationEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorSerializationEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorSerializationEvent.__init_from_json__(received.to_json())

        assert received == self.processorSerializationEvent
        assert received.checksum == self.processorSerializationEvent.checksum
        assert received.serializationFormat == "json"
        assert received.targetProcessorCurrentFrequency == 3600.0
        assert received.targetProcessorUsagePercentage == 12.5
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = ProcessorSerializationEvent(readOnly=False)
        assert target.from_bytes(self.processorSerializationEvent.to_bytes()) == True
        assert target == self.processorSerializationEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorSerializationEvent.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetProcessorCurrentFrequency", 4200.5),
            ("targetProcessorUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredProcessorSerializationEvent = ProcessorSerializationEvent(readOnly=False)
            assert alteredProcessorSerializationEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorSerializationEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorSerializationEvent.clone(readOnly=False)
        assert clone != self.processorSerializationEvent

        clone._uuid = self.processorSerializationEvent.uuid
        clone._instantiationDatetime = self.processorSerializationEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorSerializationEvent.lastModificationDatetime
        assert clone == self.processorSerializationEvent
        assert self.processorSerializationEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorSerializationEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorSerializationEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorSerializationEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorSerializationEvent.to_dict()) == True
        assert target.checksum == self.processorSerializationEvent.checksum
