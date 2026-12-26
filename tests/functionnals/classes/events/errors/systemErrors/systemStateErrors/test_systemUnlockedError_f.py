"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemUnlockedError import *

class Test_systemUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the SystemUnlockedError

            attribute:
                systemUnlockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemUnlockedError(self, readOnly: bool = False):
        return SystemUnlockedError(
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
            eventType="systemUnlockedError",
            event="system unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUnlockedError",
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
            self.systemUnlockedError = self.build_systemUnlockedError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemUnlockedError.set_target_from_instance(source) == True
        assert self.systemUnlockedError.targetId == 55
        assert self.systemUnlockedError.targetClassUuid == source.uuid
        assert self.systemUnlockedError.targetSystemName == source.systemName
        assert self.systemUnlockedError.targetSystemMachine == source.systemMachine
        assert self.systemUnlockedError.targetSystemComponentCount == 1

        assert self.systemUnlockedError.treat() == True
        assert self.systemUnlockedError.processed == True
        assert self.systemUnlockedError.untreat() == True
        assert self.systemUnlockedError.processed == False

        assert self.systemUnlockedError.lock() == True
        assert self.systemUnlockedError.set_target_from_instance(source) == False
        assert self.systemUnlockedError.update({"targetId": 1}) == False
        assert self.systemUnlockedError.unlock() == True
        assert self.systemUnlockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemUnlockedError
        except SystemUnlockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.systemUnlockedError
        with self.assertRaises(SystemError):
            raise self.systemUnlockedError
        with self.assertRaises(SystemEvent):
            raise self.systemUnlockedError
        with self.assertRaises(ClassStateError):
            raise self.systemUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise self.systemUnlockedError
        with self.assertRaises(ClassError):
            raise self.systemUnlockedError
        with self.assertRaises(ClassEvent):
            raise self.systemUnlockedError
        with self.assertRaises(Error):
            raise self.systemUnlockedError
        with self.assertRaises(Event):
            raise self.systemUnlockedError
        with self.assertRaises(Exception):
            raise self.systemUnlockedError

    def test_scenario_serialization_pipeline(self):
        received = self.systemUnlockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemUnlockedError.__init_from_bytes__(received.to_bytes())
                received = SystemUnlockedError.__init_from_json__(received.to_json())

        assert received == self.systemUnlockedError
        assert received.checksum == self.systemUnlockedError.checksum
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

        target = SystemUnlockedError(readOnly=False)
        assert target.from_bytes(self.systemUnlockedError.to_bytes()) == True
        assert target == self.systemUnlockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemUnlockedError.to_dict()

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
            alteredSystemUnlockedError = SystemUnlockedError(readOnly=False)
            assert alteredSystemUnlockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemUnlockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemUnlockedError.clone(readOnly=False)
        assert clone != self.systemUnlockedError

        clone._uuid = self.systemUnlockedError.uuid
        clone._instantiationDatetime = self.systemUnlockedError.instantiationDatetime
        clone._lastModificationDatetime = self.systemUnlockedError.lastModificationDatetime
        assert clone == self.systemUnlockedError
        assert self.systemUnlockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemUnlockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemUnlockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemUnlockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemUnlockedError.to_dict()) == True
        assert target.checksum == self.systemUnlockedError.checksum
