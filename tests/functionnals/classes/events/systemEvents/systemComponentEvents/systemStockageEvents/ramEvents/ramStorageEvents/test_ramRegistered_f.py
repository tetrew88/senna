"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramRegistered import *

class Test_ramRegistered_f(unittest.TestCase):
    """
        functional testing class of the RamRegistered

            attribute:
                ramRegistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramRegistered(self, readOnly: bool = False):
        return RamRegistered(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="ramRegistered",
            event="ram registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamRegistered",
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
            self.ramRegistered = self.build_ramRegistered()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramRegistered.set_target_from_instance(source) == True
        assert self.ramRegistered.targetId == 55
        assert self.ramRegistered.targetClassUuid == source.uuid
        assert self.ramRegistered.targetComponentName == source.componentName
        assert self.ramRegistered.targetComponentType == source.componentType
        assert self.ramRegistered.targetSystemId == source.systemId
        assert self.ramRegistered.targetFolderPath == ""
        assert self.ramRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramRegistered.treat() == True
        assert self.ramRegistered.processed == True
        assert self.ramRegistered.untreat() == True
        assert self.ramRegistered.processed == False

        assert self.ramRegistered.lock() == True
        assert self.ramRegistered.set_target_from_instance(source) == False
        assert self.ramRegistered.update({"targetId": 1}) == False
        assert self.ramRegistered.unlock() == True
        assert self.ramRegistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramRegistered
        except RamRegistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageEvent):
            raise self.ramRegistered
        with self.assertRaises(RamEvent):
            raise self.ramRegistered
        with self.assertRaises(SystemStockageRegistered):
            raise self.ramRegistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise self.ramRegistered
        with self.assertRaises(SystemStockageEvent):
            raise self.ramRegistered
        with self.assertRaises(FolderRegistered):
            raise self.ramRegistered
        with self.assertRaises(FolderStorageEvent):
            raise self.ramRegistered
        with self.assertRaises(FolderEvent):
            raise self.ramRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise self.ramRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.ramRegistered
        with self.assertRaises(SystemComponentEvent):
            raise self.ramRegistered
        with self.assertRaises(ClassStorageEvent):
            raise self.ramRegistered
        with self.assertRaises(ClassEvent):
            raise self.ramRegistered
        with self.assertRaises(Event):
            raise self.ramRegistered
        with self.assertRaises(Exception):
            raise self.ramRegistered

    def test_scenario_serialization_pipeline(self):
        received = self.ramRegistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamRegistered.__init_from_bytes__(received.to_bytes())
                received = RamRegistered.__init_from_json__(received.to_json())

        assert received == self.ramRegistered
        assert received.checksum == self.ramRegistered.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetFolderPath == "data/disk"
        assert received.targetFolderName == "disk"
        assert received.targetFolderSize == 100
        assert received.targetFolderFileCount == 12
        assert received.targetStockageTotalMemory == 1000
        assert received.targetStockageAvailableMemory == 750
        assert received.targetStockageUsagePercentage == 25.0
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = RamRegistered(readOnly=False)
        assert target.from_bytes(self.ramRegistered.to_bytes()) == True
        assert target == self.ramRegistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramRegistered.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetFolderPath", "data/new"),
            ("targetFolderName", "new"),
            ("targetFolderSize", 200),
            ("targetFolderFileCount", 13),
            ("targetStockageTotalMemory", 2000),
            ("targetStockageAvailableMemory", 100),
            ("targetStockageUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredRamRegistered = RamRegistered(readOnly=False)
            assert alteredRamRegistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamRegistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramRegistered.clone(readOnly=False)
        assert clone != self.ramRegistered

        clone._uuid = self.ramRegistered.uuid
        clone._instantiationDatetime = self.ramRegistered.instantiationDatetime
        clone._lastModificationDatetime = self.ramRegistered.lastModificationDatetime
        assert clone == self.ramRegistered
        assert self.ramRegistered.diff(clone) == {}

        clone.targetId = 88
        assert self.ramRegistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamRegistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramRegistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramRegistered.to_dict()) == True
        assert target.checksum == self.ramRegistered.checksum
