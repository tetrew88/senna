"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedCheckSystemConformity import *

class Test_failedCheckSystemConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemConformity

            attribute:
                failedCheckSystemConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemConformity(self, readOnly: bool = False):
        return FailedCheckSystemConformity(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemConformity",
            event="failed check system conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemConformity",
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
            self.failedCheckSystemConformity = self.build_failedCheckSystemConformity()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemConformity.targetId == 55
        assert self.failedCheckSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemConformity.targetSystemName == source.systemName
        assert self.failedCheckSystemConformity.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemConformity.targetSystemComponentCount == 1

        assert self.failedCheckSystemConformity.treat() == True
        assert self.failedCheckSystemConformity.processed == True
        assert self.failedCheckSystemConformity.untreat() == True
        assert self.failedCheckSystemConformity.processed == False

        assert self.failedCheckSystemConformity.lock() == True
        assert self.failedCheckSystemConformity.set_target_from_instance(source) == False
        assert self.failedCheckSystemConformity.update({"targetId": 1}) == False
        assert self.failedCheckSystemConformity.unlock() == True
        assert self.failedCheckSystemConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemConformity
        except FailedCheckSystemConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.failedCheckSystemConformity
        with self.assertRaises(SystemError):
            raise self.failedCheckSystemConformity
        with self.assertRaises(SystemEvent):
            raise self.failedCheckSystemConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckSystemConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckSystemConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemConformity
        with self.assertRaises(Error):
            raise self.failedCheckSystemConformity
        with self.assertRaises(Event):
            raise self.failedCheckSystemConformity
        with self.assertRaises(Exception):
            raise self.failedCheckSystemConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemConformity
        assert received.checksum == self.failedCheckSystemConformity.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCheckSystemConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemConformity.to_bytes()) == True
        assert target == self.failedCheckSystemConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemConformity.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCheckSystemConformity = FailedCheckSystemConformity(readOnly=False)
            assert alteredFailedCheckSystemConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemConformity.clone(readOnly=False)
        assert clone != self.failedCheckSystemConformity

        clone._uuid = self.failedCheckSystemConformity.uuid
        clone._instantiationDatetime = self.failedCheckSystemConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemConformity.lastModificationDatetime
        assert clone == self.failedCheckSystemConformity
        assert self.failedCheckSystemConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemConformity.to_dict()) == True
        assert target.checksum == self.failedCheckSystemConformity.checksum
