"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedRegisterSystem import *

class Test_failedRegisterSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystem

            attribute:
                failedRegisterSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRegisterSystem(self, readOnly: bool = False):
        return FailedRegisterSystem(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedRegisterSystem",
            event="failed register system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterSystem",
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
            self.failedRegisterSystem = self.build_failedRegisterSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRegisterSystem.set_target_from_instance(source) == True
        assert self.failedRegisterSystem.targetId == 55
        assert self.failedRegisterSystem.targetClassUuid == source.uuid
        assert self.failedRegisterSystem.targetSystemName == source.systemName
        assert self.failedRegisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedRegisterSystem.targetSystemComponentCount == 1

        assert self.failedRegisterSystem.treat() == True
        assert self.failedRegisterSystem.processed == True
        assert self.failedRegisterSystem.untreat() == True
        assert self.failedRegisterSystem.processed == False

        assert self.failedRegisterSystem.lock() == True
        assert self.failedRegisterSystem.set_target_from_instance(source) == False
        assert self.failedRegisterSystem.update({"targetId": 1}) == False
        assert self.failedRegisterSystem.unlock() == True
        assert self.failedRegisterSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRegisterSystem
        except FailedRegisterSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageError):
            raise self.failedRegisterSystem
        with self.assertRaises(SystemError):
            raise self.failedRegisterSystem
        with self.assertRaises(SystemEvent):
            raise self.failedRegisterSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedRegisterSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedRegisterSystem
        with self.assertRaises(ClassError):
            raise self.failedRegisterSystem
        with self.assertRaises(ClassEvent):
            raise self.failedRegisterSystem
        with self.assertRaises(Error):
            raise self.failedRegisterSystem
        with self.assertRaises(Event):
            raise self.failedRegisterSystem
        with self.assertRaises(Exception):
            raise self.failedRegisterSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedRegisterSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRegisterSystem.__init_from_bytes__(received.to_bytes())
                received = FailedRegisterSystem.__init_from_json__(received.to_json())

        assert received == self.failedRegisterSystem
        assert received.checksum == self.failedRegisterSystem.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedRegisterSystem(readOnly=False)
        assert target.from_bytes(self.failedRegisterSystem.to_bytes()) == True
        assert target == self.failedRegisterSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRegisterSystem.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedRegisterSystem = FailedRegisterSystem(readOnly=False)
            assert alteredFailedRegisterSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRegisterSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRegisterSystem.clone(readOnly=False)
        assert clone != self.failedRegisterSystem

        clone._uuid = self.failedRegisterSystem.uuid
        clone._instantiationDatetime = self.failedRegisterSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedRegisterSystem.lastModificationDatetime
        assert clone == self.failedRegisterSystem
        assert self.failedRegisterSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRegisterSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRegisterSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRegisterSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRegisterSystem.to_dict()) == True
        assert target.checksum == self.failedRegisterSystem.checksum
