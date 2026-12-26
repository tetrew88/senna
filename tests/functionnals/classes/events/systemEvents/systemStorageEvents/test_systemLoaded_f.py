"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemLoaded import *

class Test_systemLoaded_f(unittest.TestCase):
    """
        functional testing class of the SystemLoaded

            attribute:
                systemLoaded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemLoaded(self, readOnly: bool = False):
        return SystemLoaded(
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
            eventType="systemLoaded",
            event="system loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLoaded",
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
            self.systemLoaded = self.build_systemLoaded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemLoaded.set_target_from_instance(source) == True
        assert self.systemLoaded.targetId == 55
        assert self.systemLoaded.targetClassUuid == source.uuid
        assert self.systemLoaded.targetSystemName == source.systemName
        assert self.systemLoaded.targetSystemMachine == source.systemMachine
        assert self.systemLoaded.targetSystemComponentCount == 1

        assert self.systemLoaded.treat() == True
        assert self.systemLoaded.processed == True
        assert self.systemLoaded.untreat() == True
        assert self.systemLoaded.processed == False

        assert self.systemLoaded.lock() == True
        assert self.systemLoaded.set_target_from_instance(source) == False
        assert self.systemLoaded.update({"targetId": 1}) == False
        assert self.systemLoaded.unlock() == True
        assert self.systemLoaded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemLoaded
        except SystemLoaded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageEvent):
            raise self.systemLoaded
        with self.assertRaises(SystemEvent):
            raise self.systemLoaded
        with self.assertRaises(ClassStorageEvent):
            raise self.systemLoaded
        with self.assertRaises(ClassEvent):
            raise self.systemLoaded
        with self.assertRaises(Event):
            raise self.systemLoaded
        with self.assertRaises(Exception):
            raise self.systemLoaded

    def test_scenario_serialization_pipeline(self):
        received = self.systemLoaded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemLoaded.__init_from_bytes__(received.to_bytes())
                received = SystemLoaded.__init_from_json__(received.to_json())

        assert received == self.systemLoaded
        assert received.checksum == self.systemLoaded.checksum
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

        target = SystemLoaded(readOnly=False)
        assert target.from_bytes(self.systemLoaded.to_bytes()) == True
        assert target == self.systemLoaded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemLoaded.to_dict()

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
            alteredSystemLoaded = SystemLoaded(readOnly=False)
            assert alteredSystemLoaded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemLoaded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemLoaded.clone(readOnly=False)
        assert clone != self.systemLoaded

        clone._uuid = self.systemLoaded.uuid
        clone._instantiationDatetime = self.systemLoaded.instantiationDatetime
        clone._lastModificationDatetime = self.systemLoaded.lastModificationDatetime
        assert clone == self.systemLoaded
        assert self.systemLoaded.diff(clone) == {}

        clone.targetId = 88
        assert self.systemLoaded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemLoaded(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemLoaded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemLoaded.to_dict()) == True
        assert target.checksum == self.systemLoaded.checksum
