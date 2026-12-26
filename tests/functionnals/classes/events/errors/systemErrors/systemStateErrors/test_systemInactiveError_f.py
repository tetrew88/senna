"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemInactiveError import *

class Test_systemInactiveError_f(unittest.TestCase):
    """
        functional testing class of the SystemInactiveError

            attribute:
                systemInactiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemInactiveError(self, readOnly: bool = False):
        return SystemInactiveError(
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
            eventType="systemInactiveError",
            event="system inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInactiveError",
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
            self.systemInactiveError = self.build_systemInactiveError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemInactiveError.set_target_from_instance(source) == True
        assert self.systemInactiveError.targetId == 55
        assert self.systemInactiveError.targetClassUuid == source.uuid
        assert self.systemInactiveError.targetSystemName == source.systemName
        assert self.systemInactiveError.targetSystemMachine == source.systemMachine
        assert self.systemInactiveError.targetSystemComponentCount == 1

        assert self.systemInactiveError.treat() == True
        assert self.systemInactiveError.processed == True
        assert self.systemInactiveError.untreat() == True
        assert self.systemInactiveError.processed == False

        assert self.systemInactiveError.lock() == True
        assert self.systemInactiveError.set_target_from_instance(source) == False
        assert self.systemInactiveError.update({"targetId": 1}) == False
        assert self.systemInactiveError.unlock() == True
        assert self.systemInactiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemInactiveError
        except SystemInactiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.systemInactiveError
        with self.assertRaises(SystemError):
            raise self.systemInactiveError
        with self.assertRaises(SystemEvent):
            raise self.systemInactiveError
        with self.assertRaises(ClassStateError):
            raise self.systemInactiveError
        with self.assertRaises(ClassStateEvent):
            raise self.systemInactiveError
        with self.assertRaises(ClassError):
            raise self.systemInactiveError
        with self.assertRaises(ClassEvent):
            raise self.systemInactiveError
        with self.assertRaises(Error):
            raise self.systemInactiveError
        with self.assertRaises(Event):
            raise self.systemInactiveError
        with self.assertRaises(Exception):
            raise self.systemInactiveError

    def test_scenario_serialization_pipeline(self):
        received = self.systemInactiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemInactiveError.__init_from_bytes__(received.to_bytes())
                received = SystemInactiveError.__init_from_json__(received.to_json())

        assert received == self.systemInactiveError
        assert received.checksum == self.systemInactiveError.checksum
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

        target = SystemInactiveError(readOnly=False)
        assert target.from_bytes(self.systemInactiveError.to_bytes()) == True
        assert target == self.systemInactiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemInactiveError.to_dict()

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
            alteredSystemInactiveError = SystemInactiveError(readOnly=False)
            assert alteredSystemInactiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemInactiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemInactiveError.clone(readOnly=False)
        assert clone != self.systemInactiveError

        clone._uuid = self.systemInactiveError.uuid
        clone._instantiationDatetime = self.systemInactiveError.instantiationDatetime
        clone._lastModificationDatetime = self.systemInactiveError.lastModificationDatetime
        assert clone == self.systemInactiveError
        assert self.systemInactiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemInactiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemInactiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemInactiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemInactiveError.to_dict()) == True
        assert target.checksum == self.systemInactiveError.checksum
