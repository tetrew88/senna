"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerialized import *

class Test_processorSerialized_f(unittest.TestCase):
    """
        functional testing class of the ProcessorSerialized

            attribute:
                processorSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorSerialized(self, readOnly: bool = False):
        return ProcessorSerialized(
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
            eventType="processorSerialized",
            event="processor serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerialized",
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
            self.processorSerialized = self.build_processorSerialized()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorSerialized.set_target_from_instance(source) == True
        assert self.processorSerialized.targetId == 55
        assert self.processorSerialized.targetClassUuid == source.uuid
        assert self.processorSerialized.targetComponentName == source.componentName
        assert self.processorSerialized.targetComponentType == source.componentType
        assert self.processorSerialized.targetSystemId == source.systemId
        assert self.processorSerialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorSerialized.treat() == True
        assert self.processorSerialized.processed == True
        assert self.processorSerialized.untreat() == True
        assert self.processorSerialized.processed == False

        assert self.processorSerialized.lock() == True
        assert self.processorSerialized.set_target_from_instance(source) == False
        assert self.processorSerialized.update({"targetId": 1}) == False
        assert self.processorSerialized.unlock() == True
        assert self.processorSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorSerialized
        except ProcessorSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorSerializationEvent):
            raise self.processorSerialized
        with self.assertRaises(ProcessorEvent):
            raise self.processorSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise self.processorSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.processorSerialized
        with self.assertRaises(SystemComponentEvent):
            raise self.processorSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.processorSerialized
        with self.assertRaises(ClassEvent):
            raise self.processorSerialized
        with self.assertRaises(Event):
            raise self.processorSerialized
        with self.assertRaises(Exception):
            raise self.processorSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.processorSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorSerialized.__init_from_bytes__(received.to_bytes())
                received = ProcessorSerialized.__init_from_json__(received.to_json())

        assert received == self.processorSerialized
        assert received.checksum == self.processorSerialized.checksum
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

        target = ProcessorSerialized(readOnly=False)
        assert target.from_bytes(self.processorSerialized.to_bytes()) == True
        assert target == self.processorSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorSerialized.to_dict()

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
            alteredProcessorSerialized = ProcessorSerialized(readOnly=False)
            assert alteredProcessorSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorSerialized.clone(readOnly=False)
        assert clone != self.processorSerialized

        clone._uuid = self.processorSerialized.uuid
        clone._instantiationDatetime = self.processorSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.processorSerialized.lastModificationDatetime
        assert clone == self.processorSerialized
        assert self.processorSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.processorSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorSerialized.to_dict()) == True
        assert target.checksum == self.processorSerialized.checksum
