"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedLoadSystem import *

class Test_failedLoadSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedLoadSystem

            attribute:
                failedLoadSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLoadSystem(self, readOnly: bool = False):
        return FailedLoadSystem(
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
            eventType="failedLoadSystem",
            event="failed load system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystem",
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
            self.failedLoadSystem = self.build_failedLoadSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLoadSystem.set_target_from_instance(source) == True
        assert self.failedLoadSystem.targetId == 55
        assert self.failedLoadSystem.targetClassUuid == source.uuid
        assert self.failedLoadSystem.targetSystemName == source.systemName
        assert self.failedLoadSystem.targetSystemMachine == source.systemMachine
        assert self.failedLoadSystem.targetSystemComponentCount == 1

        assert self.failedLoadSystem.treat() == True
        assert self.failedLoadSystem.processed == True
        assert self.failedLoadSystem.untreat() == True
        assert self.failedLoadSystem.processed == False

        assert self.failedLoadSystem.lock() == True
        assert self.failedLoadSystem.set_target_from_instance(source) == False
        assert self.failedLoadSystem.update({"targetId": 1}) == False
        assert self.failedLoadSystem.unlock() == True
        assert self.failedLoadSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLoadSystem
        except FailedLoadSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageError):
            raise self.failedLoadSystem
        with self.assertRaises(SystemError):
            raise self.failedLoadSystem
        with self.assertRaises(SystemEvent):
            raise self.failedLoadSystem
        with self.assertRaises(ClassStorageError):
            raise self.failedLoadSystem
        with self.assertRaises(ClassStorageEvent):
            raise self.failedLoadSystem
        with self.assertRaises(ClassError):
            raise self.failedLoadSystem
        with self.assertRaises(ClassEvent):
            raise self.failedLoadSystem
        with self.assertRaises(Error):
            raise self.failedLoadSystem
        with self.assertRaises(Event):
            raise self.failedLoadSystem
        with self.assertRaises(Exception):
            raise self.failedLoadSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedLoadSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLoadSystem.__init_from_bytes__(received.to_bytes())
                received = FailedLoadSystem.__init_from_json__(received.to_json())

        assert received == self.failedLoadSystem
        assert received.checksum == self.failedLoadSystem.checksum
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

        target = FailedLoadSystem(readOnly=False)
        assert target.from_bytes(self.failedLoadSystem.to_bytes()) == True
        assert target == self.failedLoadSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLoadSystem.to_dict()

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
            alteredFailedLoadSystem = FailedLoadSystem(readOnly=False)
            assert alteredFailedLoadSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLoadSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLoadSystem.clone(readOnly=False)
        assert clone != self.failedLoadSystem

        clone._uuid = self.failedLoadSystem.uuid
        clone._instantiationDatetime = self.failedLoadSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedLoadSystem.lastModificationDatetime
        assert clone == self.failedLoadSystem
        assert self.failedLoadSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLoadSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLoadSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLoadSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLoadSystem.to_dict()) == True
        assert target.checksum == self.failedLoadSystem.checksum
