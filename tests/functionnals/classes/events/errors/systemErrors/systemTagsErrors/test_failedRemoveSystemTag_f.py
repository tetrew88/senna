"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedRemoveSystemTag import *

class Test_failedRemoveSystemTag_f(unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemTag

            attribute:
                failedRemoveSystemTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRemoveSystemTag(self, readOnly: bool = False):
        return FailedRemoveSystemTag(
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
            eventType="failedRemoveSystemTag",
            event="failed remove system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemTag",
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
            self.failedRemoveSystemTag = self.build_failedRemoveSystemTag()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRemoveSystemTag.set_target_from_instance(source) == True
        assert self.failedRemoveSystemTag.targetId == 55
        assert self.failedRemoveSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemTag.targetSystemName == source.systemName
        assert self.failedRemoveSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemTag.targetSystemComponentCount == 1

        assert self.failedRemoveSystemTag.treat() == True
        assert self.failedRemoveSystemTag.processed == True
        assert self.failedRemoveSystemTag.untreat() == True
        assert self.failedRemoveSystemTag.processed == False

        assert self.failedRemoveSystemTag.lock() == True
        assert self.failedRemoveSystemTag.set_target_from_instance(source) == False
        assert self.failedRemoveSystemTag.update({"targetId": 1}) == False
        assert self.failedRemoveSystemTag.unlock() == True
        assert self.failedRemoveSystemTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRemoveSystemTag
        except FailedRemoveSystemTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemTagsError):
            raise self.failedRemoveSystemTag
        with self.assertRaises(SystemError):
            raise self.failedRemoveSystemTag
        with self.assertRaises(SystemEvent):
            raise self.failedRemoveSystemTag
        with self.assertRaises(ClassTagsError):
            raise self.failedRemoveSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedRemoveSystemTag
        with self.assertRaises(ClassError):
            raise self.failedRemoveSystemTag
        with self.assertRaises(ClassEvent):
            raise self.failedRemoveSystemTag
        with self.assertRaises(Error):
            raise self.failedRemoveSystemTag
        with self.assertRaises(Event):
            raise self.failedRemoveSystemTag
        with self.assertRaises(Exception):
            raise self.failedRemoveSystemTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedRemoveSystemTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRemoveSystemTag.__init_from_bytes__(received.to_bytes())
                received = FailedRemoveSystemTag.__init_from_json__(received.to_json())

        assert received == self.failedRemoveSystemTag
        assert received.checksum == self.failedRemoveSystemTag.checksum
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

        target = FailedRemoveSystemTag(readOnly=False)
        assert target.from_bytes(self.failedRemoveSystemTag.to_bytes()) == True
        assert target == self.failedRemoveSystemTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRemoveSystemTag.to_dict()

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
            alteredFailedRemoveSystemTag = FailedRemoveSystemTag(readOnly=False)
            assert alteredFailedRemoveSystemTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRemoveSystemTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRemoveSystemTag.clone(readOnly=False)
        assert clone != self.failedRemoveSystemTag

        clone._uuid = self.failedRemoveSystemTag.uuid
        clone._instantiationDatetime = self.failedRemoveSystemTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedRemoveSystemTag.lastModificationDatetime
        assert clone == self.failedRemoveSystemTag
        assert self.failedRemoveSystemTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRemoveSystemTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRemoveSystemTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRemoveSystemTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRemoveSystemTag.to_dict()) == True
        assert target.checksum == self.failedRemoveSystemTag.checksum
