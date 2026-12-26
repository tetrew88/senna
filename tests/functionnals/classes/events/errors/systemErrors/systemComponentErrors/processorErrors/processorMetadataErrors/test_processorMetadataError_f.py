"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.processorMetadataError import *

class Test_processorMetadataError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorMetadataError

            attribute:
                processorMetadataError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorMetadataError(self, readOnly: bool = False):
        return ProcessorMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="processorMetadataError",
            event="processor metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorMetadataError",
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
            self.processorMetadataError = self.build_processorMetadataError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorMetadataError.set_target_from_instance(source) == True
        assert self.processorMetadataError.targetId == 55
        assert self.processorMetadataError.targetClassUuid == source.uuid
        assert self.processorMetadataError.targetComponentName == source.componentName
        assert self.processorMetadataError.targetComponentType == source.componentType
        assert self.processorMetadataError.targetSystemId == source.systemId
        assert self.processorMetadataError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorMetadataError.treat() == True
        assert self.processorMetadataError.processed == True
        assert self.processorMetadataError.untreat() == True
        assert self.processorMetadataError.processed == False

        assert self.processorMetadataError.lock() == True
        assert self.processorMetadataError.set_target_from_instance(source) == False
        assert self.processorMetadataError.update({"targetId": 1}) == False
        assert self.processorMetadataError.unlock() == True
        assert self.processorMetadataError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorMetadataError
        except ProcessorMetadataError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorMetadataError
        with self.assertRaises(ProcessorEvent):
            raise self.processorMetadataError
        with self.assertRaises(SystemComponentMetadataError):
            raise self.processorMetadataError
        with self.assertRaises(SystemComponentError):
            raise self.processorMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorMetadataError
        with self.assertRaises(ClassMetadataError):
            raise self.processorMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorMetadataError
        with self.assertRaises(ClassError):
            raise self.processorMetadataError
        with self.assertRaises(ClassEvent):
            raise self.processorMetadataError
        with self.assertRaises(Error):
            raise self.processorMetadataError
        with self.assertRaises(Event):
            raise self.processorMetadataError
        with self.assertRaises(Exception):
            raise self.processorMetadataError

    def test_scenario_serialization_pipeline(self):
        received = self.processorMetadataError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorMetadataError.__init_from_bytes__(received.to_bytes())
                received = ProcessorMetadataError.__init_from_json__(received.to_json())

        assert received == self.processorMetadataError
        assert received.checksum == self.processorMetadataError.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = ProcessorMetadataError(readOnly=False)
        assert target.from_bytes(self.processorMetadataError.to_bytes()) == True
        assert target == self.processorMetadataError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorMetadataError.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredProcessorMetadataError = ProcessorMetadataError(readOnly=False)
            assert alteredProcessorMetadataError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorMetadataError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorMetadataError.clone(readOnly=False)
        assert clone != self.processorMetadataError

        clone._uuid = self.processorMetadataError.uuid
        clone._instantiationDatetime = self.processorMetadataError.instantiationDatetime
        clone._lastModificationDatetime = self.processorMetadataError.lastModificationDatetime
        assert clone == self.processorMetadataError
        assert self.processorMetadataError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorMetadataError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorMetadataError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorMetadataError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorMetadataError.to_dict()) == True
        assert target.checksum == self.processorMetadataError.checksum
