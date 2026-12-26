"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedUpdateProcessorTags import *

class Test_failedUpdateProcessorTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorTags

            attribute:
                failedUpdateProcessorTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorTags(self, readOnly: bool = False):
        return FailedUpdateProcessorTags(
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
            eventType="failedUpdateProcessorTags",
            event="failed update processor tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorTags",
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
            self.failedUpdateProcessorTags = self.build_failedUpdateProcessorTags()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTags.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorTags.targetId == 55
        assert self.failedUpdateProcessorTags.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTags.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTags.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTags.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTags.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTags.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorTags.treat() == True
        assert self.failedUpdateProcessorTags.processed == True
        assert self.failedUpdateProcessorTags.untreat() == True
        assert self.failedUpdateProcessorTags.processed == False

        assert self.failedUpdateProcessorTags.lock() == True
        assert self.failedUpdateProcessorTags.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorTags.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorTags.unlock() == True
        assert self.failedUpdateProcessorTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorTags
        except FailedUpdateProcessorTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTagsError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorTags
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorTags
        assert received.checksum == self.failedUpdateProcessorTags.checksum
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

        target = FailedUpdateProcessorTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorTags.to_bytes()) == True
        assert target == self.failedUpdateProcessorTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorTags.to_dict()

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
            alteredFailedUpdateProcessorTags = FailedUpdateProcessorTags(readOnly=False)
            assert alteredFailedUpdateProcessorTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorTags.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorTags

        clone._uuid = self.failedUpdateProcessorTags.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorTags.lastModificationDatetime
        assert clone == self.failedUpdateProcessorTags
        assert self.failedUpdateProcessorTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorTags.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorTags.checksum
