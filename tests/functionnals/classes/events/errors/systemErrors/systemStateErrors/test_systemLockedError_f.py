"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemLockedError import *

class Test_systemLockedError_f(unittest.TestCase):
    """
        functional testing class of the SystemLockedError

            attribute:
                systemLockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemLockedError(self, readOnly: bool = False):
        return SystemLockedError(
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
            eventType="systemLockedError",
            event="system locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLockedError",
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
            self.systemLockedError = self.build_systemLockedError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemLockedError.set_target_from_instance(source) == True
        assert self.systemLockedError.targetId == 55
        assert self.systemLockedError.targetClassUuid == source.uuid
        assert self.systemLockedError.targetSystemName == source.systemName
        assert self.systemLockedError.targetSystemMachine == source.systemMachine
        assert self.systemLockedError.targetSystemComponentCount == 1

        assert self.systemLockedError.treat() == True
        assert self.systemLockedError.processed == True
        assert self.systemLockedError.untreat() == True
        assert self.systemLockedError.processed == False

        assert self.systemLockedError.lock() == True
        assert self.systemLockedError.set_target_from_instance(source) == False
        assert self.systemLockedError.update({"targetId": 1}) == False
        assert self.systemLockedError.unlock() == True
        assert self.systemLockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemLockedError
        except SystemLockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.systemLockedError
        with self.assertRaises(SystemError):
            raise self.systemLockedError
        with self.assertRaises(SystemEvent):
            raise self.systemLockedError
        with self.assertRaises(ClassStateError):
            raise self.systemLockedError
        with self.assertRaises(ClassStateEvent):
            raise self.systemLockedError
        with self.assertRaises(ClassError):
            raise self.systemLockedError
        with self.assertRaises(ClassEvent):
            raise self.systemLockedError
        with self.assertRaises(Error):
            raise self.systemLockedError
        with self.assertRaises(Event):
            raise self.systemLockedError
        with self.assertRaises(Exception):
            raise self.systemLockedError

    def test_scenario_serialization_pipeline(self):
        received = self.systemLockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemLockedError.__init_from_bytes__(received.to_bytes())
                received = SystemLockedError.__init_from_json__(received.to_json())

        assert received == self.systemLockedError
        assert received.checksum == self.systemLockedError.checksum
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

        target = SystemLockedError(readOnly=False)
        assert target.from_bytes(self.systemLockedError.to_bytes()) == True
        assert target == self.systemLockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemLockedError.to_dict()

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
            alteredSystemLockedError = SystemLockedError(readOnly=False)
            assert alteredSystemLockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemLockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemLockedError.clone(readOnly=False)
        assert clone != self.systemLockedError

        clone._uuid = self.systemLockedError.uuid
        clone._instantiationDatetime = self.systemLockedError.instantiationDatetime
        clone._lastModificationDatetime = self.systemLockedError.lastModificationDatetime
        assert clone == self.systemLockedError
        assert self.systemLockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemLockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemLockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemLockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemLockedError.to_dict()) == True
        assert target.checksum == self.systemLockedError.checksum
