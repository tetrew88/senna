"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorExtraData import *

class Test_failedUpdateProcessorExtraData_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorExtraData

            attribute:
                failedUpdateProcessorExtraData: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorExtraData(self, readOnly: bool = False):
        return FailedUpdateProcessorExtraData(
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
            eventType="failedUpdateProcessorExtraData",
            event="failed update processor extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorExtraData",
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
            self.failedUpdateProcessorExtraData = self.build_failedUpdateProcessorExtraData()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorExtraData.targetId == 55
        assert self.failedUpdateProcessorExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorExtraData.targetComponentName == source.componentName
        assert self.failedUpdateProcessorExtraData.targetComponentType == source.componentType
        assert self.failedUpdateProcessorExtraData.targetSystemId == source.systemId
        assert self.failedUpdateProcessorExtraData.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorExtraData.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorExtraData.treat() == True
        assert self.failedUpdateProcessorExtraData.processed == True
        assert self.failedUpdateProcessorExtraData.untreat() == True
        assert self.failedUpdateProcessorExtraData.processed == False

        assert self.failedUpdateProcessorExtraData.lock() == True
        assert self.failedUpdateProcessorExtraData.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorExtraData.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorExtraData.unlock() == True
        assert self.failedUpdateProcessorExtraData.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorExtraData
        except FailedUpdateProcessorExtraData as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorExtraData
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorExtraData

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorExtraData

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorExtraData.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorExtraData.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorExtraData
        assert received.checksum == self.failedUpdateProcessorExtraData.checksum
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

        target = FailedUpdateProcessorExtraData(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorExtraData.to_bytes()) == True
        assert target == self.failedUpdateProcessorExtraData

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorExtraData.to_dict()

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
            alteredFailedUpdateProcessorExtraData = FailedUpdateProcessorExtraData(readOnly=False)
            assert alteredFailedUpdateProcessorExtraData.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorExtraData.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorExtraData.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorExtraData

        clone._uuid = self.failedUpdateProcessorExtraData.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorExtraData.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorExtraData.lastModificationDatetime
        assert clone == self.failedUpdateProcessorExtraData
        assert self.failedUpdateProcessorExtraData.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorExtraData.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorExtraData(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorExtraData.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorExtraData.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorExtraData.checksum
