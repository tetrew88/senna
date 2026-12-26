"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemPriorityError import *

class Test_systemPriorityError_f(unittest.TestCase):
    """
        functional testing class of the SystemPriorityError

            attribute:
                systemPriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemPriorityError(self, readOnly: bool = False):
        return SystemPriorityError(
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
            eventType="systemPriorityError",
            event="system priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemPriorityError",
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
            self.systemPriorityError = self.build_systemPriorityError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemPriorityError.set_target_from_instance(source) == True
        assert self.systemPriorityError.targetId == 55
        assert self.systemPriorityError.targetClassUuid == source.uuid
        assert self.systemPriorityError.targetSystemName == source.systemName
        assert self.systemPriorityError.targetSystemMachine == source.systemMachine
        assert self.systemPriorityError.targetSystemComponentCount == 1

        assert self.systemPriorityError.treat() == True
        assert self.systemPriorityError.processed == True
        assert self.systemPriorityError.untreat() == True
        assert self.systemPriorityError.processed == False

        assert self.systemPriorityError.lock() == True
        assert self.systemPriorityError.set_target_from_instance(source) == False
        assert self.systemPriorityError.update({"targetId": 1}) == False
        assert self.systemPriorityError.unlock() == True
        assert self.systemPriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemPriorityError
        except SystemPriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStateError):
            raise self.systemPriorityError
        with self.assertRaises(SystemError):
            raise self.systemPriorityError
        with self.assertRaises(SystemEvent):
            raise self.systemPriorityError
        with self.assertRaises(ClassStateError):
            raise self.systemPriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.systemPriorityError
        with self.assertRaises(ClassError):
            raise self.systemPriorityError
        with self.assertRaises(ClassEvent):
            raise self.systemPriorityError
        with self.assertRaises(Error):
            raise self.systemPriorityError
        with self.assertRaises(Event):
            raise self.systemPriorityError
        with self.assertRaises(Exception):
            raise self.systemPriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.systemPriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemPriorityError.__init_from_bytes__(received.to_bytes())
                received = SystemPriorityError.__init_from_json__(received.to_json())

        assert received == self.systemPriorityError
        assert received.checksum == self.systemPriorityError.checksum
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

        target = SystemPriorityError(readOnly=False)
        assert target.from_bytes(self.systemPriorityError.to_bytes()) == True
        assert target == self.systemPriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemPriorityError.to_dict()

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
            alteredSystemPriorityError = SystemPriorityError(readOnly=False)
            assert alteredSystemPriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemPriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemPriorityError.clone(readOnly=False)
        assert clone != self.systemPriorityError

        clone._uuid = self.systemPriorityError.uuid
        clone._instantiationDatetime = self.systemPriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.systemPriorityError.lastModificationDatetime
        assert clone == self.systemPriorityError
        assert self.systemPriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemPriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemPriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemPriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemPriorityError.to_dict()) == True
        assert target.checksum == self.systemPriorityError.checksum
