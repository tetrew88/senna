"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemExpiredError import *

class Test_systemExpiredError_f(unittest.TestCase):
    """
        functional testing class of the SystemExpiredError

            attribute:
                systemExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemExpiredError(self, readOnly: bool = False):
        return SystemExpiredError(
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
            eventType="systemExpiredError",
            event="system expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExpiredError",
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
            self.systemExpiredError = self.build_systemExpiredError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemExpiredError.set_target_from_instance(source) == True
        assert self.systemExpiredError.targetId == 55
        assert self.systemExpiredError.targetClassUuid == source.uuid
        assert self.systemExpiredError.targetSystemName == source.systemName
        assert self.systemExpiredError.targetSystemMachine == source.systemMachine
        assert self.systemExpiredError.targetSystemComponentCount == 1

        assert self.systemExpiredError.treat() == True
        assert self.systemExpiredError.processed == True
        assert self.systemExpiredError.untreat() == True
        assert self.systemExpiredError.processed == False

        assert self.systemExpiredError.lock() == True
        assert self.systemExpiredError.set_target_from_instance(source) == False
        assert self.systemExpiredError.update({"targetId": 1}) == False
        assert self.systemExpiredError.unlock() == True
        assert self.systemExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemExpiredError
        except SystemExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemLifeCycleError):
            raise self.systemExpiredError
        with self.assertRaises(SystemError):
            raise self.systemExpiredError
        with self.assertRaises(SystemEvent):
            raise self.systemExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.systemExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemExpiredError
        with self.assertRaises(ClassError):
            raise self.systemExpiredError
        with self.assertRaises(ClassEvent):
            raise self.systemExpiredError
        with self.assertRaises(Error):
            raise self.systemExpiredError
        with self.assertRaises(Event):
            raise self.systemExpiredError
        with self.assertRaises(Exception):
            raise self.systemExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.systemExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemExpiredError.__init_from_bytes__(received.to_bytes())
                received = SystemExpiredError.__init_from_json__(received.to_json())

        assert received == self.systemExpiredError
        assert received.checksum == self.systemExpiredError.checksum
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemExpiredError(readOnly=False)
        assert target.from_bytes(self.systemExpiredError.to_bytes()) == True
        assert target == self.systemExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemExpiredError.to_dict()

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
            alteredSystemExpiredError = SystemExpiredError(readOnly=False)
            assert alteredSystemExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemExpiredError.clone(readOnly=False)
        assert clone != self.systemExpiredError

        clone._uuid = self.systemExpiredError.uuid
        clone._instantiationDatetime = self.systemExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.systemExpiredError.lastModificationDatetime
        assert clone == self.systemExpiredError
        assert self.systemExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemExpiredError.to_dict()) == True
        assert target.checksum == self.systemExpiredError.checksum
