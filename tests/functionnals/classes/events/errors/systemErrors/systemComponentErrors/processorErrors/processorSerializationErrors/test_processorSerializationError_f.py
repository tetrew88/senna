"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.processorSerializationError import *

class Test_processorSerializationError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorSerializationError

            attribute:
                processorSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorSerializationError(self, readOnly: bool = False):
        return ProcessorSerializationError(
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
            eventType="processorSerializationError",
            event="processor serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerializationError",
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
            self.processorSerializationError = self.build_processorSerializationError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorSerializationError.set_target_from_instance(source) == True
        assert self.processorSerializationError.targetId == 55
        assert self.processorSerializationError.targetClassUuid == source.uuid
        assert self.processorSerializationError.targetComponentName == source.componentName
        assert self.processorSerializationError.targetComponentType == source.componentType
        assert self.processorSerializationError.targetSystemId == source.systemId
        assert self.processorSerializationError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorSerializationError.treat() == True
        assert self.processorSerializationError.processed == True
        assert self.processorSerializationError.untreat() == True
        assert self.processorSerializationError.processed == False

        assert self.processorSerializationError.lock() == True
        assert self.processorSerializationError.set_target_from_instance(source) == False
        assert self.processorSerializationError.update({"targetId": 1}) == False
        assert self.processorSerializationError.unlock() == True
        assert self.processorSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorSerializationError
        except ProcessorSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorSerializationError
        with self.assertRaises(ProcessorEvent):
            raise self.processorSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise self.processorSerializationError
        with self.assertRaises(SystemComponentError):
            raise self.processorSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.processorSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.processorSerializationError
        with self.assertRaises(ClassError):
            raise self.processorSerializationError
        with self.assertRaises(ClassEvent):
            raise self.processorSerializationError
        with self.assertRaises(Error):
            raise self.processorSerializationError
        with self.assertRaises(Event):
            raise self.processorSerializationError
        with self.assertRaises(Exception):
            raise self.processorSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.processorSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorSerializationError.__init_from_bytes__(received.to_bytes())
                received = ProcessorSerializationError.__init_from_json__(received.to_json())

        assert received == self.processorSerializationError
        assert received.checksum == self.processorSerializationError.checksum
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

        target = ProcessorSerializationError(readOnly=False)
        assert target.from_bytes(self.processorSerializationError.to_bytes()) == True
        assert target == self.processorSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorSerializationError.to_dict()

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
            alteredProcessorSerializationError = ProcessorSerializationError(readOnly=False)
            assert alteredProcessorSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorSerializationError.clone(readOnly=False)
        assert clone != self.processorSerializationError

        clone._uuid = self.processorSerializationError.uuid
        clone._instantiationDatetime = self.processorSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.processorSerializationError.lastModificationDatetime
        assert clone == self.processorSerializationError
        assert self.processorSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorSerializationError.to_dict()) == True
        assert target.checksum == self.processorSerializationError.checksum
