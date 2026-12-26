"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedAddProcessorTag import *

class Test_failedAddProcessorTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddProcessorTag

            attribute:
                failedAddProcessorTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddProcessorTag(self, readOnly: bool = False):
        return FailedAddProcessorTag(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedAddProcessorTag",
            event="failed add processor tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddProcessorTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddProcessorTag",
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
            self.failedAddProcessorTag = self.build_failedAddProcessorTag()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddProcessorTag.set_target_from_instance(source) == True
        assert self.failedAddProcessorTag.targetId == 55
        assert self.failedAddProcessorTag.targetClassUuid == source.uuid
        assert self.failedAddProcessorTag.targetComponentName == source.componentName
        assert self.failedAddProcessorTag.targetComponentType == source.componentType
        assert self.failedAddProcessorTag.targetSystemId == source.systemId
        assert self.failedAddProcessorTag.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedAddProcessorTag.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedAddProcessorTag.treat() == True
        assert self.failedAddProcessorTag.processed == True
        assert self.failedAddProcessorTag.untreat() == True
        assert self.failedAddProcessorTag.processed == False

        assert self.failedAddProcessorTag.lock() == True
        assert self.failedAddProcessorTag.set_target_from_instance(source) == False
        assert self.failedAddProcessorTag.update({"targetId": 1}) == False
        assert self.failedAddProcessorTag.unlock() == True
        assert self.failedAddProcessorTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddProcessorTag
        except FailedAddProcessorTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTagsError):
            raise self.failedAddProcessorTag
        with self.assertRaises(ProcessorError):
            raise self.failedAddProcessorTag
        with self.assertRaises(ProcessorEvent):
            raise self.failedAddProcessorTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise self.failedAddProcessorTag
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedAddProcessorTag
        with self.assertRaises(SystemComponentError):
            raise self.failedAddProcessorTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedAddProcessorTag
        with self.assertRaises(ClassTagsError):
            raise self.failedAddProcessorTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedAddProcessorTag
        with self.assertRaises(ClassError):
            raise self.failedAddProcessorTag
        with self.assertRaises(ClassEvent):
            raise self.failedAddProcessorTag
        with self.assertRaises(Error):
            raise self.failedAddProcessorTag
        with self.assertRaises(Event):
            raise self.failedAddProcessorTag
        with self.assertRaises(Exception):
            raise self.failedAddProcessorTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddProcessorTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddProcessorTag.__init_from_bytes__(received.to_bytes())
                received = FailedAddProcessorTag.__init_from_json__(received.to_json())

        assert received == self.failedAddProcessorTag
        assert received.checksum == self.failedAddProcessorTag.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = FailedAddProcessorTag(readOnly=False)
        assert target.from_bytes(self.failedAddProcessorTag.to_bytes()) == True
        assert target == self.failedAddProcessorTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddProcessorTag.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredFailedAddProcessorTag = FailedAddProcessorTag(readOnly=False)
            assert alteredFailedAddProcessorTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddProcessorTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddProcessorTag.clone(readOnly=False)
        assert clone != self.failedAddProcessorTag

        clone._uuid = self.failedAddProcessorTag.uuid
        clone._instantiationDatetime = self.failedAddProcessorTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddProcessorTag.lastModificationDatetime
        assert clone == self.failedAddProcessorTag
        assert self.failedAddProcessorTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddProcessorTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddProcessorTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddProcessorTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddProcessorTag.to_dict()) == True
        assert target.checksum == self.failedAddProcessorTag.checksum
