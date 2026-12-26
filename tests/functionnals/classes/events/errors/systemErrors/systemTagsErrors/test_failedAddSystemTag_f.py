"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedAddSystemTag import *

class Test_failedAddSystemTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddSystemTag

            attribute:
                failedAddSystemTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddSystemTag(self, readOnly: bool = False):
        return FailedAddSystemTag(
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
            eventType="failedAddSystemTag",
            event="failed add system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemTag",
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
            self.failedAddSystemTag = self.build_failedAddSystemTag()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddSystemTag.set_target_from_instance(source) == True
        assert self.failedAddSystemTag.targetId == 55
        assert self.failedAddSystemTag.targetClassUuid == source.uuid
        assert self.failedAddSystemTag.targetSystemName == source.systemName
        assert self.failedAddSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemTag.targetSystemComponentCount == 1

        assert self.failedAddSystemTag.treat() == True
        assert self.failedAddSystemTag.processed == True
        assert self.failedAddSystemTag.untreat() == True
        assert self.failedAddSystemTag.processed == False

        assert self.failedAddSystemTag.lock() == True
        assert self.failedAddSystemTag.set_target_from_instance(source) == False
        assert self.failedAddSystemTag.update({"targetId": 1}) == False
        assert self.failedAddSystemTag.unlock() == True
        assert self.failedAddSystemTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddSystemTag
        except FailedAddSystemTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsError):
            raise self.failedAddSystemTag
        with self.assertRaises(SystemError):
            raise self.failedAddSystemTag
        with self.assertRaises(SystemEvent):
            raise self.failedAddSystemTag
        with self.assertRaises(ClassTagsError):
            raise self.failedAddSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedAddSystemTag
        with self.assertRaises(ClassError):
            raise self.failedAddSystemTag
        with self.assertRaises(ClassEvent):
            raise self.failedAddSystemTag
        with self.assertRaises(Error):
            raise self.failedAddSystemTag
        with self.assertRaises(Event):
            raise self.failedAddSystemTag
        with self.assertRaises(Exception):
            raise self.failedAddSystemTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddSystemTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddSystemTag.__init_from_bytes__(received.to_bytes())
                received = FailedAddSystemTag.__init_from_json__(received.to_json())

        assert received == self.failedAddSystemTag
        assert received.checksum == self.failedAddSystemTag.checksum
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

        target = FailedAddSystemTag(readOnly=False)
        assert target.from_bytes(self.failedAddSystemTag.to_bytes()) == True
        assert target == self.failedAddSystemTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddSystemTag.to_dict()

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
            alteredFailedAddSystemTag = FailedAddSystemTag(readOnly=False)
            assert alteredFailedAddSystemTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddSystemTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddSystemTag.clone(readOnly=False)
        assert clone != self.failedAddSystemTag

        clone._uuid = self.failedAddSystemTag.uuid
        clone._instantiationDatetime = self.failedAddSystemTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddSystemTag.lastModificationDatetime
        assert clone == self.failedAddSystemTag
        assert self.failedAddSystemTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddSystemTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddSystemTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddSystemTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddSystemTag.to_dict()) == True
        assert target.checksum == self.failedAddSystemTag.checksum
