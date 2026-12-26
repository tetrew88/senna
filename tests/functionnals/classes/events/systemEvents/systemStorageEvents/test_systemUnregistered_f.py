"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemUnregistered import *

class Test_systemUnregistered_f(unittest.TestCase):
    """
        functional testing class of the SystemUnregistered

            attribute:
                systemUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemUnregistered(self, readOnly: bool = False):
        return SystemUnregistered(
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
            eventType="systemUnregistered",
            event="system unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUnregistered",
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
            self.systemUnregistered = self.build_systemUnregistered()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemUnregistered.set_target_from_instance(source) == True
        assert self.systemUnregistered.targetId == 55
        assert self.systemUnregistered.targetClassUuid == source.uuid
        assert self.systemUnregistered.targetSystemName == source.systemName
        assert self.systemUnregistered.targetSystemMachine == source.systemMachine
        assert self.systemUnregistered.targetSystemComponentCount == 1

        assert self.systemUnregistered.treat() == True
        assert self.systemUnregistered.processed == True
        assert self.systemUnregistered.untreat() == True
        assert self.systemUnregistered.processed == False

        assert self.systemUnregistered.lock() == True
        assert self.systemUnregistered.set_target_from_instance(source) == False
        assert self.systemUnregistered.update({"targetId": 1}) == False
        assert self.systemUnregistered.unlock() == True
        assert self.systemUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemUnregistered
        except SystemUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageEvent):
            raise self.systemUnregistered
        with self.assertRaises(SystemEvent):
            raise self.systemUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.systemUnregistered
        with self.assertRaises(ClassEvent):
            raise self.systemUnregistered
        with self.assertRaises(Event):
            raise self.systemUnregistered
        with self.assertRaises(Exception):
            raise self.systemUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.systemUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemUnregistered.__init_from_bytes__(received.to_bytes())
                received = SystemUnregistered.__init_from_json__(received.to_json())

        assert received == self.systemUnregistered
        assert received.checksum == self.systemUnregistered.checksum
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

        target = SystemUnregistered(readOnly=False)
        assert target.from_bytes(self.systemUnregistered.to_bytes()) == True
        assert target == self.systemUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemUnregistered.to_dict()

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
            alteredSystemUnregistered = SystemUnregistered(readOnly=False)
            assert alteredSystemUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemUnregistered.clone(readOnly=False)
        assert clone != self.systemUnregistered

        clone._uuid = self.systemUnregistered.uuid
        clone._instantiationDatetime = self.systemUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.systemUnregistered.lastModificationDatetime
        assert clone == self.systemUnregistered
        assert self.systemUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.systemUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemUnregistered.to_dict()) == True
        assert target.checksum == self.systemUnregistered.checksum
