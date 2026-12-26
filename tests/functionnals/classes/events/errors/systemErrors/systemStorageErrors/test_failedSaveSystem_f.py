"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedSaveSystem import *

class Test_failedSaveSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedSaveSystem

            attribute:
                failedSaveSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSaveSystem(self, readOnly: bool = False):
        return FailedSaveSystem(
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
            eventType="failedSaveSystem",
            event="failed save system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveSystem",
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
            self.failedSaveSystem = self.build_failedSaveSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSaveSystem.set_target_from_instance(source) == True
        assert self.failedSaveSystem.targetId == 55
        assert self.failedSaveSystem.targetClassUuid == source.uuid
        assert self.failedSaveSystem.targetSystemName == source.systemName
        assert self.failedSaveSystem.targetSystemMachine == source.systemMachine
        assert self.failedSaveSystem.targetSystemComponentCount == 1

        assert self.failedSaveSystem.treat() == True
        assert self.failedSaveSystem.processed == True
        assert self.failedSaveSystem.untreat() == True
        assert self.failedSaveSystem.processed == False

        assert self.failedSaveSystem.lock() == True
        assert self.failedSaveSystem.set_target_from_instance(source) == False
        assert self.failedSaveSystem.update({"targetId": 1}) == False
        assert self.failedSaveSystem.unlock() == True
        assert self.failedSaveSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSaveSystem
        except FailedSaveSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageError):
            raise self.failedSaveSystem
        with self.assertRaises(SystemError):
            raise self.failedSaveSystem
        with self.assertRaises(SystemEvent):
            raise self.failedSaveSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedSaveSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedSaveSystem
        with self.assertRaises(ClassError):
            raise self.failedSaveSystem
        with self.assertRaises(ClassEvent):
            raise self.failedSaveSystem
        with self.assertRaises(Error):
            raise self.failedSaveSystem
        with self.assertRaises(Event):
            raise self.failedSaveSystem
        with self.assertRaises(Exception):
            raise self.failedSaveSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedSaveSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSaveSystem.__init_from_bytes__(received.to_bytes())
                received = FailedSaveSystem.__init_from_json__(received.to_json())

        assert received == self.failedSaveSystem
        assert received.checksum == self.failedSaveSystem.checksum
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

        target = FailedSaveSystem(readOnly=False)
        assert target.from_bytes(self.failedSaveSystem.to_bytes()) == True
        assert target == self.failedSaveSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSaveSystem.to_dict()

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
            alteredFailedSaveSystem = FailedSaveSystem(readOnly=False)
            assert alteredFailedSaveSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSaveSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSaveSystem.clone(readOnly=False)
        assert clone != self.failedSaveSystem

        clone._uuid = self.failedSaveSystem.uuid
        clone._instantiationDatetime = self.failedSaveSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedSaveSystem.lastModificationDatetime
        assert clone == self.failedSaveSystem
        assert self.failedSaveSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSaveSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSaveSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSaveSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSaveSystem.to_dict()) == True
        assert target.checksum == self.failedSaveSystem.checksum
