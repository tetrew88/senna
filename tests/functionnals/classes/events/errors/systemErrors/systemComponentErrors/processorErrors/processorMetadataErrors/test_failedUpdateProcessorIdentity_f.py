"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorIdentity import *

class Test_failedUpdateProcessorIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorIdentity

            attribute:
                failedUpdateProcessorIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorIdentity(self, readOnly: bool = False):
        return FailedUpdateProcessorIdentity(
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
            eventType="failedUpdateProcessorIdentity",
            event="failed update processor identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorIdentity",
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
            self.failedUpdateProcessorIdentity = self.build_failedUpdateProcessorIdentity()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorIdentity.targetId == 55
        assert self.failedUpdateProcessorIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorIdentity.targetComponentName == source.componentName
        assert self.failedUpdateProcessorIdentity.targetComponentType == source.componentType
        assert self.failedUpdateProcessorIdentity.targetSystemId == source.systemId
        assert self.failedUpdateProcessorIdentity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorIdentity.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorIdentity.treat() == True
        assert self.failedUpdateProcessorIdentity.processed == True
        assert self.failedUpdateProcessorIdentity.untreat() == True
        assert self.failedUpdateProcessorIdentity.processed == False

        assert self.failedUpdateProcessorIdentity.lock() == True
        assert self.failedUpdateProcessorIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorIdentity.unlock() == True
        assert self.failedUpdateProcessorIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorIdentity
        except FailedUpdateProcessorIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorIdentity
        assert received.checksum == self.failedUpdateProcessorIdentity.checksum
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

        target = FailedUpdateProcessorIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorIdentity.to_bytes()) == True
        assert target == self.failedUpdateProcessorIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorIdentity.to_dict()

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
            alteredFailedUpdateProcessorIdentity = FailedUpdateProcessorIdentity(readOnly=False)
            assert alteredFailedUpdateProcessorIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorIdentity

        clone._uuid = self.failedUpdateProcessorIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorIdentity.lastModificationDatetime
        assert clone == self.failedUpdateProcessorIdentity
        assert self.failedUpdateProcessorIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorIdentity.checksum
