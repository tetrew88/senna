"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedUnregisterSystem import *

class Test_failedUnregisterSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystem

            attribute:
                failedUnregisterSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterSystem(self, readOnly: bool = False):
        return FailedUnregisterSystem(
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
            eventType="failedUnregisterSystem",
            event="failed unregister system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystem",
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
            self.failedUnregisterSystem = self.build_failedUnregisterSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterSystem.set_target_from_instance(source) == True
        assert self.failedUnregisterSystem.targetId == 55
        assert self.failedUnregisterSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterSystem.targetSystemName == source.systemName
        assert self.failedUnregisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedUnregisterSystem.targetSystemComponentCount == 1

        assert self.failedUnregisterSystem.treat() == True
        assert self.failedUnregisterSystem.processed == True
        assert self.failedUnregisterSystem.untreat() == True
        assert self.failedUnregisterSystem.processed == False

        assert self.failedUnregisterSystem.lock() == True
        assert self.failedUnregisterSystem.set_target_from_instance(source) == False
        assert self.failedUnregisterSystem.update({"targetId": 1}) == False
        assert self.failedUnregisterSystem.unlock() == True
        assert self.failedUnregisterSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterSystem
        except FailedUnregisterSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageError):
            raise self.failedUnregisterSystem
        with self.assertRaises(SystemError):
            raise self.failedUnregisterSystem
        with self.assertRaises(SystemEvent):
            raise self.failedUnregisterSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterSystem
        with self.assertRaises(ClassError):
            raise self.failedUnregisterSystem
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterSystem
        with self.assertRaises(Error):
            raise self.failedUnregisterSystem
        with self.assertRaises(Event):
            raise self.failedUnregisterSystem
        with self.assertRaises(Exception):
            raise self.failedUnregisterSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterSystem.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterSystem.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterSystem
        assert received.checksum == self.failedUnregisterSystem.checksum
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

        target = FailedUnregisterSystem(readOnly=False)
        assert target.from_bytes(self.failedUnregisterSystem.to_bytes()) == True
        assert target == self.failedUnregisterSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterSystem.to_dict()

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
            alteredFailedUnregisterSystem = FailedUnregisterSystem(readOnly=False)
            assert alteredFailedUnregisterSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterSystem.clone(readOnly=False)
        assert clone != self.failedUnregisterSystem

        clone._uuid = self.failedUnregisterSystem.uuid
        clone._instantiationDatetime = self.failedUnregisterSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterSystem.lastModificationDatetime
        assert clone == self.failedUnregisterSystem
        assert self.failedUnregisterSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterSystem.to_dict()) == True
        assert target.checksum == self.failedUnregisterSystem.checksum
