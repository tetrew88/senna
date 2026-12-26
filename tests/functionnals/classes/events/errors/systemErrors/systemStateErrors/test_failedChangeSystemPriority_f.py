"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemPriority import *

class Test_failedChangeSystemPriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemPriority

            attribute:
                failedChangeSystemPriority: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeSystemPriority(self, readOnly: bool = False):
        return FailedChangeSystemPriority(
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
            eventType="failedChangeSystemPriority",
            event="failed change system priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemPriority",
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
            self.failedChangeSystemPriority = self.build_failedChangeSystemPriority()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeSystemPriority.set_target_from_instance(source) == True
        assert self.failedChangeSystemPriority.targetId == 55
        assert self.failedChangeSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemPriority.targetSystemName == source.systemName
        assert self.failedChangeSystemPriority.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemPriority.targetSystemComponentCount == 1

        assert self.failedChangeSystemPriority.treat() == True
        assert self.failedChangeSystemPriority.processed == True
        assert self.failedChangeSystemPriority.untreat() == True
        assert self.failedChangeSystemPriority.processed == False

        assert self.failedChangeSystemPriority.lock() == True
        assert self.failedChangeSystemPriority.set_target_from_instance(source) == False
        assert self.failedChangeSystemPriority.update({"targetId": 1}) == False
        assert self.failedChangeSystemPriority.unlock() == True
        assert self.failedChangeSystemPriority.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeSystemPriority
        except FailedChangeSystemPriority as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.failedChangeSystemPriority
        with self.assertRaises(SystemError):
            raise self.failedChangeSystemPriority
        with self.assertRaises(SystemEvent):
            raise self.failedChangeSystemPriority
        with self.assertRaises(ClassStateError):
            raise self.failedChangeSystemPriority
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeSystemPriority
        with self.assertRaises(ClassError):
            raise self.failedChangeSystemPriority
        with self.assertRaises(ClassEvent):
            raise self.failedChangeSystemPriority
        with self.assertRaises(Error):
            raise self.failedChangeSystemPriority
        with self.assertRaises(Event):
            raise self.failedChangeSystemPriority
        with self.assertRaises(Exception):
            raise self.failedChangeSystemPriority

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeSystemPriority

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeSystemPriority.__init_from_bytes__(received.to_bytes())
                received = FailedChangeSystemPriority.__init_from_json__(received.to_json())

        assert received == self.failedChangeSystemPriority
        assert received.checksum == self.failedChangeSystemPriority.checksum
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

        target = FailedChangeSystemPriority(readOnly=False)
        assert target.from_bytes(self.failedChangeSystemPriority.to_bytes()) == True
        assert target == self.failedChangeSystemPriority

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeSystemPriority.to_dict()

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
            alteredFailedChangeSystemPriority = FailedChangeSystemPriority(readOnly=False)
            assert alteredFailedChangeSystemPriority.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeSystemPriority.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeSystemPriority.clone(readOnly=False)
        assert clone != self.failedChangeSystemPriority

        clone._uuid = self.failedChangeSystemPriority.uuid
        clone._instantiationDatetime = self.failedChangeSystemPriority.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeSystemPriority.lastModificationDatetime
        assert clone == self.failedChangeSystemPriority
        assert self.failedChangeSystemPriority.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeSystemPriority.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeSystemPriority(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeSystemPriority.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeSystemPriority.to_dict()) == True
        assert target.checksum == self.failedChangeSystemPriority.checksum
