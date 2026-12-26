"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorDescription import *

class Test_failedUpdateProcessorDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorDescription

            attribute:
                failedUpdateProcessorDescription: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorDescription(self, readOnly: bool = False):
        return FailedUpdateProcessorDescription(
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
            eventType="failedUpdateProcessorDescription",
            event="failed update processor description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorDescription",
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
            self.failedUpdateProcessorDescription = self.build_failedUpdateProcessorDescription()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorDescription.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorDescription.targetId == 55
        assert self.failedUpdateProcessorDescription.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorDescription.targetComponentName == source.componentName
        assert self.failedUpdateProcessorDescription.targetComponentType == source.componentType
        assert self.failedUpdateProcessorDescription.targetSystemId == source.systemId
        assert self.failedUpdateProcessorDescription.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorDescription.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorDescription.treat() == True
        assert self.failedUpdateProcessorDescription.processed == True
        assert self.failedUpdateProcessorDescription.untreat() == True
        assert self.failedUpdateProcessorDescription.processed == False

        assert self.failedUpdateProcessorDescription.lock() == True
        assert self.failedUpdateProcessorDescription.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorDescription.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorDescription.unlock() == True
        assert self.failedUpdateProcessorDescription.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorDescription
        except FailedUpdateProcessorDescription as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorDescription
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorDescription

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorDescription

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorDescription.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorDescription.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorDescription
        assert received.checksum == self.failedUpdateProcessorDescription.checksum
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

        target = FailedUpdateProcessorDescription(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorDescription.to_bytes()) == True
        assert target == self.failedUpdateProcessorDescription

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorDescription.to_dict()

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
            alteredFailedUpdateProcessorDescription = FailedUpdateProcessorDescription(readOnly=False)
            assert alteredFailedUpdateProcessorDescription.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorDescription.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorDescription.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorDescription

        clone._uuid = self.failedUpdateProcessorDescription.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorDescription.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorDescription.lastModificationDatetime
        assert clone == self.failedUpdateProcessorDescription
        assert self.failedUpdateProcessorDescription.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorDescription.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorDescription(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorDescription.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorDescription.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorDescription.checksum
