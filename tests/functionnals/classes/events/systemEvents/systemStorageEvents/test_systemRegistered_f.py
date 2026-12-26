"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemRegistered import *

class Test_systemRegistered_f(unittest.TestCase):
    """
        functional testing class of the SystemRegistered

            attribute:
                systemRegistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemRegistered(self, readOnly: bool = False):
        return SystemRegistered(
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
            eventType="systemRegistered",
            event="system registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemRegistered",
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
            self.systemRegistered = self.build_systemRegistered()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemRegistered.set_target_from_instance(source) == True
        assert self.systemRegistered.targetId == 55
        assert self.systemRegistered.targetClassUuid == source.uuid
        assert self.systemRegistered.targetSystemName == source.systemName
        assert self.systemRegistered.targetSystemMachine == source.systemMachine
        assert self.systemRegistered.targetSystemComponentCount == 1

        assert self.systemRegistered.treat() == True
        assert self.systemRegistered.processed == True
        assert self.systemRegistered.untreat() == True
        assert self.systemRegistered.processed == False

        assert self.systemRegistered.lock() == True
        assert self.systemRegistered.set_target_from_instance(source) == False
        assert self.systemRegistered.update({"targetId": 1}) == False
        assert self.systemRegistered.unlock() == True
        assert self.systemRegistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemRegistered
        except SystemRegistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageEvent):
            raise self.systemRegistered
        with self.assertRaises(SystemEvent):
            raise self.systemRegistered
        with self.assertRaises(ClassStorageEvent):
            raise self.systemRegistered
        with self.assertRaises(ClassEvent):
            raise self.systemRegistered
        with self.assertRaises(Event):
            raise self.systemRegistered
        with self.assertRaises(Exception):
            raise self.systemRegistered

    def test_scenario_serialization_pipeline(self):
        received = self.systemRegistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemRegistered.__init_from_bytes__(received.to_bytes())
                received = SystemRegistered.__init_from_json__(received.to_json())

        assert received == self.systemRegistered
        assert received.checksum == self.systemRegistered.checksum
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

        target = SystemRegistered(readOnly=False)
        assert target.from_bytes(self.systemRegistered.to_bytes()) == True
        assert target == self.systemRegistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemRegistered.to_dict()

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
            alteredSystemRegistered = SystemRegistered(readOnly=False)
            assert alteredSystemRegistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemRegistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemRegistered.clone(readOnly=False)
        assert clone != self.systemRegistered

        clone._uuid = self.systemRegistered.uuid
        clone._instantiationDatetime = self.systemRegistered.instantiationDatetime
        clone._lastModificationDatetime = self.systemRegistered.lastModificationDatetime
        assert clone == self.systemRegistered
        assert self.systemRegistered.diff(clone) == {}

        clone.targetId = 88
        assert self.systemRegistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemRegistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemRegistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemRegistered.to_dict()) == True
        assert target.checksum == self.systemRegistered.checksum
