"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemActiveError import *

class Test_systemActiveError_f(unittest.TestCase):
    """
        functional testing class of the SystemActiveError

            attribute:
                systemActiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemActiveError(self, readOnly: bool = False):
        return SystemActiveError(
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
            eventType="systemActiveError",
            event="system active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemActiveError",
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
            self.systemActiveError = self.build_systemActiveError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemActiveError.set_target_from_instance(source) == True
        assert self.systemActiveError.targetId == 55
        assert self.systemActiveError.targetClassUuid == source.uuid
        assert self.systemActiveError.targetSystemName == source.systemName
        assert self.systemActiveError.targetSystemMachine == source.systemMachine
        assert self.systemActiveError.targetSystemComponentCount == 1

        assert self.systemActiveError.treat() == True
        assert self.systemActiveError.processed == True
        assert self.systemActiveError.untreat() == True
        assert self.systemActiveError.processed == False

        assert self.systemActiveError.lock() == True
        assert self.systemActiveError.set_target_from_instance(source) == False
        assert self.systemActiveError.update({"targetId": 1}) == False
        assert self.systemActiveError.unlock() == True
        assert self.systemActiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemActiveError
        except SystemActiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.systemActiveError
        with self.assertRaises(SystemError):
            raise self.systemActiveError
        with self.assertRaises(SystemEvent):
            raise self.systemActiveError
        with self.assertRaises(ClassStateError):
            raise self.systemActiveError
        with self.assertRaises(ClassStateEvent):
            raise self.systemActiveError
        with self.assertRaises(ClassError):
            raise self.systemActiveError
        with self.assertRaises(ClassEvent):
            raise self.systemActiveError
        with self.assertRaises(Error):
            raise self.systemActiveError
        with self.assertRaises(Event):
            raise self.systemActiveError
        with self.assertRaises(Exception):
            raise self.systemActiveError

    def test_scenario_serialization_pipeline(self):
        received = self.systemActiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemActiveError.__init_from_bytes__(received.to_bytes())
                received = SystemActiveError.__init_from_json__(received.to_json())

        assert received == self.systemActiveError
        assert received.checksum == self.systemActiveError.checksum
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

        target = SystemActiveError(readOnly=False)
        assert target.from_bytes(self.systemActiveError.to_bytes()) == True
        assert target == self.systemActiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemActiveError.to_dict()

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
            alteredSystemActiveError = SystemActiveError(readOnly=False)
            assert alteredSystemActiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemActiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemActiveError.clone(readOnly=False)
        assert clone != self.systemActiveError

        clone._uuid = self.systemActiveError.uuid
        clone._instantiationDatetime = self.systemActiveError.instantiationDatetime
        clone._lastModificationDatetime = self.systemActiveError.lastModificationDatetime
        assert clone == self.systemActiveError
        assert self.systemActiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemActiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemActiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemActiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemActiveError.to_dict()) == True
        assert target.checksum == self.systemActiveError.checksum
