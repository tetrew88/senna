"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedSerializeProcessor import *

class Test_failedSerializeProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeProcessor

            attribute:
                failedSerializeProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSerializeProcessor(self, readOnly: bool = False):
        return FailedSerializeProcessor(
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
            eventType="failedSerializeProcessor",
            event="failed serialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeProcessor",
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
            self.failedSerializeProcessor = self.build_failedSerializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSerializeProcessor.set_target_from_instance(source) == True
        assert self.failedSerializeProcessor.targetId == 55
        assert self.failedSerializeProcessor.targetClassUuid == source.uuid
        assert self.failedSerializeProcessor.targetComponentName == source.componentName
        assert self.failedSerializeProcessor.targetComponentType == source.componentType
        assert self.failedSerializeProcessor.targetSystemId == source.systemId
        assert self.failedSerializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSerializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedSerializeProcessor.treat() == True
        assert self.failedSerializeProcessor.processed == True
        assert self.failedSerializeProcessor.untreat() == True
        assert self.failedSerializeProcessor.processed == False

        assert self.failedSerializeProcessor.lock() == True
        assert self.failedSerializeProcessor.set_target_from_instance(source) == False
        assert self.failedSerializeProcessor.update({"targetId": 1}) == False
        assert self.failedSerializeProcessor.unlock() == True
        assert self.failedSerializeProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSerializeProcessor
        except FailedSerializeProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorSerializationError):
            raise self.failedSerializeProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedSerializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedSerializeProcessor
        with self.assertRaises(FailedSerializeSystemComponent):
            raise self.failedSerializeProcessor
        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedSerializeProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedSerializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSerializeProcessor
        with self.assertRaises(ClassSerializationError):
            raise self.failedSerializeProcessor
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedSerializeProcessor
        with self.assertRaises(ClassError):
            raise self.failedSerializeProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedSerializeProcessor
        with self.assertRaises(Error):
            raise self.failedSerializeProcessor
        with self.assertRaises(Event):
            raise self.failedSerializeProcessor
        with self.assertRaises(Exception):
            raise self.failedSerializeProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedSerializeProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSerializeProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedSerializeProcessor.__init_from_json__(received.to_json())

        assert received == self.failedSerializeProcessor
        assert received.checksum == self.failedSerializeProcessor.checksum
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

        target = FailedSerializeProcessor(readOnly=False)
        assert target.from_bytes(self.failedSerializeProcessor.to_bytes()) == True
        assert target == self.failedSerializeProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSerializeProcessor.to_dict()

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
            alteredFailedSerializeProcessor = FailedSerializeProcessor(readOnly=False)
            assert alteredFailedSerializeProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSerializeProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSerializeProcessor.clone(readOnly=False)
        assert clone != self.failedSerializeProcessor

        clone._uuid = self.failedSerializeProcessor.uuid
        clone._instantiationDatetime = self.failedSerializeProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedSerializeProcessor.lastModificationDatetime
        assert clone == self.failedSerializeProcessor
        assert self.failedSerializeProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSerializeProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSerializeProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSerializeProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSerializeProcessor.to_dict()) == True
        assert target.checksum == self.failedSerializeProcessor.checksum
