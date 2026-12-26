"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorSourceName import *

class Test_failedUpdateProcessorSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorSourceName

            attribute:
                failedUpdateProcessorSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorSourceName(self, readOnly: bool = False):
        return FailedUpdateProcessorSourceName(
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
            eventType="failedUpdateProcessorSourceName",
            event="failed update processor source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorSourceName",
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
            self.failedUpdateProcessorSourceName = self.build_failedUpdateProcessorSourceName()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorSourceName.targetId == 55
        assert self.failedUpdateProcessorSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorSourceName.targetComponentName == source.componentName
        assert self.failedUpdateProcessorSourceName.targetComponentType == source.componentType
        assert self.failedUpdateProcessorSourceName.targetSystemId == source.systemId
        assert self.failedUpdateProcessorSourceName.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorSourceName.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorSourceName.treat() == True
        assert self.failedUpdateProcessorSourceName.processed == True
        assert self.failedUpdateProcessorSourceName.untreat() == True
        assert self.failedUpdateProcessorSourceName.processed == False

        assert self.failedUpdateProcessorSourceName.lock() == True
        assert self.failedUpdateProcessorSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorSourceName.unlock() == True
        assert self.failedUpdateProcessorSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorSourceName
        except FailedUpdateProcessorSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorSourceName
        assert received.checksum == self.failedUpdateProcessorSourceName.checksum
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

        target = FailedUpdateProcessorSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorSourceName.to_bytes()) == True
        assert target == self.failedUpdateProcessorSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorSourceName.to_dict()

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
            alteredFailedUpdateProcessorSourceName = FailedUpdateProcessorSourceName(readOnly=False)
            assert alteredFailedUpdateProcessorSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorSourceName

        clone._uuid = self.failedUpdateProcessorSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorSourceName.lastModificationDatetime
        assert clone == self.failedUpdateProcessorSourceName
        assert self.failedUpdateProcessorSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorSourceName.checksum
