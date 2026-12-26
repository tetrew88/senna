"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageUnregistered import *

class Test_systemStockageUnregistered_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageUnregistered

            attribute:
                systemStockageUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageUnregistered(self, readOnly: bool = False):
        return SystemStockageUnregistered(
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
            eventType="systemStockageUnregistered",
            event="system stockage unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnregistered",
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
            self.systemStockageUnregistered = self.build_systemStockageUnregistered()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageUnregistered.set_target_from_instance(source) == True
        assert self.systemStockageUnregistered.targetId == 55
        assert self.systemStockageUnregistered.targetClassUuid == source.uuid
        assert self.systemStockageUnregistered.targetComponentName == source.componentName
        assert self.systemStockageUnregistered.targetComponentType == source.componentType
        assert self.systemStockageUnregistered.targetSystemId == source.systemId
        assert self.systemStockageUnregistered.targetFolderPath == source.folderPath
        assert self.systemStockageUnregistered.targetFolderName == source.folderName
        assert self.systemStockageUnregistered.targetFolderSize == source.folderSize
        assert self.systemStockageUnregistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageUnregistered.treat() == True
        assert self.systemStockageUnregistered.processed == True
        assert self.systemStockageUnregistered.untreat() == True
        assert self.systemStockageUnregistered.processed == False

        assert self.systemStockageUnregistered.lock() == True
        assert self.systemStockageUnregistered.set_target_from_instance(source) == False
        assert self.systemStockageUnregistered.update({"targetId": 1}) == False
        assert self.systemStockageUnregistered.unlock() == True
        assert self.systemStockageUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageUnregistered
        except SystemStockageUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStorageEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(FolderUnregistered):
            raise self.systemStockageUnregistered
        with self.assertRaises(FolderStorageEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(FolderEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise self.systemStockageUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(ClassEvent):
            raise self.systemStockageUnregistered
        with self.assertRaises(Event):
            raise self.systemStockageUnregistered
        with self.assertRaises(Exception):
            raise self.systemStockageUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageUnregistered.__init_from_bytes__(received.to_bytes())
                received = SystemStockageUnregistered.__init_from_json__(received.to_json())

        assert received == self.systemStockageUnregistered
        assert received.checksum == self.systemStockageUnregistered.checksum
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

        target = SystemStockageUnregistered(readOnly=False)
        assert target.from_bytes(self.systemStockageUnregistered.to_bytes()) == True
        assert target == self.systemStockageUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageUnregistered.to_dict()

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
            alteredSystemStockageUnregistered = SystemStockageUnregistered(readOnly=False)
            assert alteredSystemStockageUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageUnregistered.clone(readOnly=False)
        assert clone != self.systemStockageUnregistered

        clone._uuid = self.systemStockageUnregistered.uuid
        clone._instantiationDatetime = self.systemStockageUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageUnregistered.lastModificationDatetime
        assert clone == self.systemStockageUnregistered
        assert self.systemStockageUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageUnregistered.to_dict()) == True
        assert target.checksum == self.systemStockageUnregistered.checksum
