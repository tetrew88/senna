"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedDeserializeProcessor import *

class Test_failedDeserializeProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProcessor

            attribute:
                failedDeserializeProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDeserializeProcessor(self, readOnly: bool = False):
        return FailedDeserializeProcessor(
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
            eventType="failedDeserializeProcessor",
            event="failed deserialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeProcessor",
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
            self.failedDeserializeProcessor = self.build_failedDeserializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDeserializeProcessor.set_target_from_instance(source) == True
        assert self.failedDeserializeProcessor.targetId == 55
        assert self.failedDeserializeProcessor.targetClassUuid == source.uuid
        assert self.failedDeserializeProcessor.targetComponentName == source.componentName
        assert self.failedDeserializeProcessor.targetComponentType == source.componentType
        assert self.failedDeserializeProcessor.targetSystemId == source.systemId
        assert self.failedDeserializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDeserializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedDeserializeProcessor.treat() == True
        assert self.failedDeserializeProcessor.processed == True
        assert self.failedDeserializeProcessor.untreat() == True
        assert self.failedDeserializeProcessor.processed == False

        assert self.failedDeserializeProcessor.lock() == True
        assert self.failedDeserializeProcessor.set_target_from_instance(source) == False
        assert self.failedDeserializeProcessor.update({"targetId": 1}) == False
        assert self.failedDeserializeProcessor.unlock() == True
        assert self.failedDeserializeProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDeserializeProcessor
        except FailedDeserializeProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorSerializationError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedDeserializeProcessor
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise self.failedDeserializeProcessor
        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ClassSerializationError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ClassError):
            raise self.failedDeserializeProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedDeserializeProcessor
        with self.assertRaises(Error):
            raise self.failedDeserializeProcessor
        with self.assertRaises(Event):
            raise self.failedDeserializeProcessor
        with self.assertRaises(Exception):
            raise self.failedDeserializeProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedDeserializeProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDeserializeProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedDeserializeProcessor.__init_from_json__(received.to_json())

        assert received == self.failedDeserializeProcessor
        assert received.checksum == self.failedDeserializeProcessor.checksum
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

        target = FailedDeserializeProcessor(readOnly=False)
        assert target.from_bytes(self.failedDeserializeProcessor.to_bytes()) == True
        assert target == self.failedDeserializeProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDeserializeProcessor.to_dict()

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
            alteredFailedDeserializeProcessor = FailedDeserializeProcessor(readOnly=False)
            assert alteredFailedDeserializeProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDeserializeProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDeserializeProcessor.clone(readOnly=False)
        assert clone != self.failedDeserializeProcessor

        clone._uuid = self.failedDeserializeProcessor.uuid
        clone._instantiationDatetime = self.failedDeserializeProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedDeserializeProcessor.lastModificationDatetime
        assert clone == self.failedDeserializeProcessor
        assert self.failedDeserializeProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDeserializeProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDeserializeProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDeserializeProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDeserializeProcessor.to_dict()) == True
        assert target.checksum == self.failedDeserializeProcessor.checksum
