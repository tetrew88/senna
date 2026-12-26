"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemLifeCycleError import *

class Test_systemLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the SystemLifeCycleError

            attribute:
                systemLifeCycleError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemLifeCycleError(self, readOnly: bool = False):
        return SystemLifeCycleError(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemLifeCycleError",
            event="system life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLifeCycleError",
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
            self.systemLifeCycleError = self.build_systemLifeCycleError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemLifeCycleError.set_target_from_instance(source) == True
        assert self.systemLifeCycleError.targetId == 55
        assert self.systemLifeCycleError.targetClassUuid == source.uuid
        assert self.systemLifeCycleError.targetSystemName == source.systemName
        assert self.systemLifeCycleError.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleError.targetSystemComponentCount == 1

        assert self.systemLifeCycleError.treat() == True
        assert self.systemLifeCycleError.processed == True
        assert self.systemLifeCycleError.untreat() == True
        assert self.systemLifeCycleError.processed == False

        assert self.systemLifeCycleError.lock() == True
        assert self.systemLifeCycleError.set_target_from_instance(source) == False
        assert self.systemLifeCycleError.update({"targetId": 1}) == False
        assert self.systemLifeCycleError.unlock() == True
        assert self.systemLifeCycleError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemLifeCycleError
        except SystemLifeCycleError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemLifeCycleError
        with self.assertRaises(SystemEvent):
            raise self.systemLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise self.systemLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemLifeCycleError
        with self.assertRaises(ClassError):
            raise self.systemLifeCycleError
        with self.assertRaises(ClassEvent):
            raise self.systemLifeCycleError
        with self.assertRaises(Error):
            raise self.systemLifeCycleError
        with self.assertRaises(Event):
            raise self.systemLifeCycleError
        with self.assertRaises(Exception):
            raise self.systemLifeCycleError

    def test_scenario_serialization_pipeline(self):
        received = self.systemLifeCycleError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemLifeCycleError.__init_from_bytes__(received.to_bytes())
                received = SystemLifeCycleError.__init_from_json__(received.to_json())

        assert received == self.systemLifeCycleError
        assert received.checksum == self.systemLifeCycleError.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemLifeCycleError(readOnly=False)
        assert target.from_bytes(self.systemLifeCycleError.to_bytes()) == True
        assert target == self.systemLifeCycleError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemLifeCycleError.to_dict()

        for key, alteredValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemLifeCycleError = SystemLifeCycleError(readOnly=False)
            assert alteredSystemLifeCycleError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemLifeCycleError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemLifeCycleError.clone(readOnly=False)
        assert clone != self.systemLifeCycleError

        clone._uuid = self.systemLifeCycleError.uuid
        clone._instantiationDatetime = self.systemLifeCycleError.instantiationDatetime
        clone._lastModificationDatetime = self.systemLifeCycleError.lastModificationDatetime
        assert clone == self.systemLifeCycleError
        assert self.systemLifeCycleError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemLifeCycleError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemLifeCycleError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemLifeCycleError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemLifeCycleError.to_dict()) == True
        assert target.checksum == self.systemLifeCycleError.checksum
