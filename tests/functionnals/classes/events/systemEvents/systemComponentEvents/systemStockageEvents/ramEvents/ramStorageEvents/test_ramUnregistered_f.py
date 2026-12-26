"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramUnregistered import *

class Test_ramUnregistered_f(unittest.TestCase):
    """
        functional testing class of the RamUnregistered

            attribute:
                ramUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramUnregistered(self, readOnly: bool = False):
        return RamUnregistered(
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
            eventType="ramUnregistered",
            event="ram unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUnregistered",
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
            self.ramUnregistered = self.build_ramUnregistered()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramUnregistered.set_target_from_instance(source) == True
        assert self.ramUnregistered.targetId == 55
        assert self.ramUnregistered.targetClassUuid == source.uuid
        assert self.ramUnregistered.targetComponentName == source.componentName
        assert self.ramUnregistered.targetComponentType == source.componentType
        assert self.ramUnregistered.targetSystemId == source.systemId
        assert self.ramUnregistered.targetFolderPath == ""
        assert self.ramUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramUnregistered.treat() == True
        assert self.ramUnregistered.processed == True
        assert self.ramUnregistered.untreat() == True
        assert self.ramUnregistered.processed == False

        assert self.ramUnregistered.lock() == True
        assert self.ramUnregistered.set_target_from_instance(source) == False
        assert self.ramUnregistered.update({"targetId": 1}) == False
        assert self.ramUnregistered.unlock() == True
        assert self.ramUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramUnregistered
        except RamUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageEvent):
            raise self.ramUnregistered
        with self.assertRaises(RamEvent):
            raise self.ramUnregistered
        with self.assertRaises(SystemStockageUnregistered):
            raise self.ramUnregistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise self.ramUnregistered
        with self.assertRaises(SystemStockageEvent):
            raise self.ramUnregistered
        with self.assertRaises(FolderUnregistered):
            raise self.ramUnregistered
        with self.assertRaises(FolderStorageEvent):
            raise self.ramUnregistered
        with self.assertRaises(FolderEvent):
            raise self.ramUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise self.ramUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.ramUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise self.ramUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.ramUnregistered
        with self.assertRaises(ClassEvent):
            raise self.ramUnregistered
        with self.assertRaises(Event):
            raise self.ramUnregistered
        with self.assertRaises(Exception):
            raise self.ramUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.ramUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamUnregistered.__init_from_bytes__(received.to_bytes())
                received = RamUnregistered.__init_from_json__(received.to_json())

        assert received == self.ramUnregistered
        assert received.checksum == self.ramUnregistered.checksum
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

        target = RamUnregistered(readOnly=False)
        assert target.from_bytes(self.ramUnregistered.to_bytes()) == True
        assert target == self.ramUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramUnregistered.to_dict()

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
            alteredRamUnregistered = RamUnregistered(readOnly=False)
            assert alteredRamUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramUnregistered.clone(readOnly=False)
        assert clone != self.ramUnregistered

        clone._uuid = self.ramUnregistered.uuid
        clone._instantiationDatetime = self.ramUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.ramUnregistered.lastModificationDatetime
        assert clone == self.ramUnregistered
        assert self.ramUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.ramUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramUnregistered.to_dict()) == True
        assert target.checksum == self.ramUnregistered.checksum
