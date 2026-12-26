"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemSaved import *

class Test_systemSaved_f(unittest.TestCase):
    """
        functional testing class of the SystemSaved

            attribute:
                systemSaved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemSaved(self, readOnly: bool = False):
        return SystemSaved(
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
            eventType="systemSaved",
            event="system saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSaved",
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
            self.systemSaved = self.build_systemSaved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemSaved.set_target_from_instance(source) == True
        assert self.systemSaved.targetId == 55
        assert self.systemSaved.targetClassUuid == source.uuid
        assert self.systemSaved.targetSystemName == source.systemName
        assert self.systemSaved.targetSystemMachine == source.systemMachine
        assert self.systemSaved.targetSystemComponentCount == 1

        assert self.systemSaved.treat() == True
        assert self.systemSaved.processed == True
        assert self.systemSaved.untreat() == True
        assert self.systemSaved.processed == False

        assert self.systemSaved.lock() == True
        assert self.systemSaved.set_target_from_instance(source) == False
        assert self.systemSaved.update({"targetId": 1}) == False
        assert self.systemSaved.unlock() == True
        assert self.systemSaved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemSaved
        except SystemSaved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStorageEvent):
            raise self.systemSaved
        with self.assertRaises(SystemEvent):
            raise self.systemSaved
        with self.assertRaises(ClassStorageEvent):
            raise self.systemSaved
        with self.assertRaises(ClassEvent):
            raise self.systemSaved
        with self.assertRaises(Event):
            raise self.systemSaved
        with self.assertRaises(Exception):
            raise self.systemSaved

    def test_scenario_serialization_pipeline(self):
        received = self.systemSaved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemSaved.__init_from_bytes__(received.to_bytes())
                received = SystemSaved.__init_from_json__(received.to_json())

        assert received == self.systemSaved
        assert received.checksum == self.systemSaved.checksum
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

        target = SystemSaved(readOnly=False)
        assert target.from_bytes(self.systemSaved.to_bytes()) == True
        assert target == self.systemSaved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemSaved.to_dict()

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
            alteredSystemSaved = SystemSaved(readOnly=False)
            assert alteredSystemSaved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemSaved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemSaved.clone(readOnly=False)
        assert clone != self.systemSaved

        clone._uuid = self.systemSaved.uuid
        clone._instantiationDatetime = self.systemSaved.instantiationDatetime
        clone._lastModificationDatetime = self.systemSaved.lastModificationDatetime
        assert clone == self.systemSaved
        assert self.systemSaved.diff(clone) == {}

        clone.targetId = 88
        assert self.systemSaved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemSaved(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemSaved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemSaved.to_dict()) == True
        assert target.checksum == self.systemSaved.checksum
