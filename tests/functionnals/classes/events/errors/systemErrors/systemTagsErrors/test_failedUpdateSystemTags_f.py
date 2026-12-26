"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedUpdateSystemTags import *

class Test_failedUpdateSystemTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemTags

            attribute:
                failedUpdateSystemTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemTags(self, readOnly: bool = False):
        return FailedUpdateSystemTags(
            id=1,
            targetTag="office",
            tagAction="added",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemTags",
            event="failed update system tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemTags",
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
            self.failedUpdateSystemTags = self.build_failedUpdateSystemTags()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemTags.targetId == 55
        assert self.failedUpdateSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTags.targetSystemName == source.systemName
        assert self.failedUpdateSystemTags.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTags.targetSystemComponentCount == 1

        assert self.failedUpdateSystemTags.treat() == True
        assert self.failedUpdateSystemTags.processed == True
        assert self.failedUpdateSystemTags.untreat() == True
        assert self.failedUpdateSystemTags.processed == False

        assert self.failedUpdateSystemTags.lock() == True
        assert self.failedUpdateSystemTags.set_target_from_instance(source) == False
        assert self.failedUpdateSystemTags.update({"targetId": 1}) == False
        assert self.failedUpdateSystemTags.unlock() == True
        assert self.failedUpdateSystemTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemTags
        except FailedUpdateSystemTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsError):
            raise self.failedUpdateSystemTags
        with self.assertRaises(SystemError):
            raise self.failedUpdateSystemTags
        with self.assertRaises(SystemEvent):
            raise self.failedUpdateSystemTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateSystemTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateSystemTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemTags
        with self.assertRaises(Error):
            raise self.failedUpdateSystemTags
        with self.assertRaises(Event):
            raise self.failedUpdateSystemTags
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemTags
        assert received.checksum == self.failedUpdateSystemTags.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystemTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemTags.to_bytes()) == True
        assert target == self.failedUpdateSystemTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemTags.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedUpdateSystemTags = FailedUpdateSystemTags(readOnly=False)
            assert alteredFailedUpdateSystemTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemTags.clone(readOnly=False)
        assert clone != self.failedUpdateSystemTags

        clone._uuid = self.failedUpdateSystemTags.uuid
        clone._instantiationDatetime = self.failedUpdateSystemTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemTags.lastModificationDatetime
        assert clone == self.failedUpdateSystemTags
        assert self.failedUpdateSystemTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemTags.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemTags.checksum
