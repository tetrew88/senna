"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorDeserialized import *

class Test_processorDeserialized_f(unittest.TestCase):
    """
        functional testing class of the ProcessorDeserialized

            attribute:
                processorDeserialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorDeserialized(self, readOnly: bool = False):
        return ProcessorDeserialized(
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
            eventType="processorDeserialized",
            event="processor deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDeserialized",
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
            self.processorDeserialized = self.build_processorDeserialized()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorDeserialized.set_target_from_instance(source) == True
        assert self.processorDeserialized.targetId == 55
        assert self.processorDeserialized.targetClassUuid == source.uuid
        assert self.processorDeserialized.targetComponentName == source.componentName
        assert self.processorDeserialized.targetComponentType == source.componentType
        assert self.processorDeserialized.targetSystemId == source.systemId
        assert self.processorDeserialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDeserialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorDeserialized.treat() == True
        assert self.processorDeserialized.processed == True
        assert self.processorDeserialized.untreat() == True
        assert self.processorDeserialized.processed == False

        assert self.processorDeserialized.lock() == True
        assert self.processorDeserialized.set_target_from_instance(source) == False
        assert self.processorDeserialized.update({"targetId": 1}) == False
        assert self.processorDeserialized.unlock() == True
        assert self.processorDeserialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorDeserialized
        except ProcessorDeserialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorSerializationEvent):
            raise self.processorDeserialized
        with self.assertRaises(ProcessorEvent):
            raise self.processorDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise self.processorDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.processorDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise self.processorDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.processorDeserialized
        with self.assertRaises(ClassEvent):
            raise self.processorDeserialized
        with self.assertRaises(Event):
            raise self.processorDeserialized
        with self.assertRaises(Exception):
            raise self.processorDeserialized

    def test_scenario_serialization_pipeline(self):
        received = self.processorDeserialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorDeserialized.__init_from_bytes__(received.to_bytes())
                received = ProcessorDeserialized.__init_from_json__(received.to_json())

        assert received == self.processorDeserialized
        assert received.checksum == self.processorDeserialized.checksum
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

        target = ProcessorDeserialized(readOnly=False)
        assert target.from_bytes(self.processorDeserialized.to_bytes()) == True
        assert target == self.processorDeserialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorDeserialized.to_dict()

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
            alteredProcessorDeserialized = ProcessorDeserialized(readOnly=False)
            assert alteredProcessorDeserialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorDeserialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorDeserialized.clone(readOnly=False)
        assert clone != self.processorDeserialized

        clone._uuid = self.processorDeserialized.uuid
        clone._instantiationDatetime = self.processorDeserialized.instantiationDatetime
        clone._lastModificationDatetime = self.processorDeserialized.lastModificationDatetime
        assert clone == self.processorDeserialized
        assert self.processorDeserialized.diff(clone) == {}

        clone.targetId = 88
        assert self.processorDeserialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorDeserialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorDeserialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorDeserialized.to_dict()) == True
        assert target.checksum == self.processorDeserialized.checksum
