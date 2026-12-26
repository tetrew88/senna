"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageRegistered import *

class Test_systemStockageRegistered_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageRegistered

            attribute:
                systemStockageRegistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageRegistered(self, readOnly: bool = False):
        return SystemStockageRegistered(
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
            eventType="systemStockageRegistered",
            event="system stockage registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageRegistered",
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
            self.systemStockageRegistered = self.build_systemStockageRegistered()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageRegistered.set_target_from_instance(source) == True
        assert self.systemStockageRegistered.targetId == 55
        assert self.systemStockageRegistered.targetClassUuid == source.uuid
        assert self.systemStockageRegistered.targetComponentName == source.componentName
        assert self.systemStockageRegistered.targetComponentType == source.componentType
        assert self.systemStockageRegistered.targetSystemId == source.systemId
        assert self.systemStockageRegistered.targetFolderPath == source.folderPath
        assert self.systemStockageRegistered.targetFolderName == source.folderName
        assert self.systemStockageRegistered.targetFolderSize == source.folderSize
        assert self.systemStockageRegistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageRegistered.treat() == True
        assert self.systemStockageRegistered.processed == True
        assert self.systemStockageRegistered.untreat() == True
        assert self.systemStockageRegistered.processed == False

        assert self.systemStockageRegistered.lock() == True
        assert self.systemStockageRegistered.set_target_from_instance(source) == False
        assert self.systemStockageRegistered.update({"targetId": 1}) == False
        assert self.systemStockageRegistered.unlock() == True
        assert self.systemStockageRegistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageRegistered
        except SystemStockageRegistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStorageEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(FolderRegistered):
            raise self.systemStockageRegistered
        with self.assertRaises(FolderStorageEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(FolderEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise self.systemStockageRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(ClassStorageEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(ClassEvent):
            raise self.systemStockageRegistered
        with self.assertRaises(Event):
            raise self.systemStockageRegistered
        with self.assertRaises(Exception):
            raise self.systemStockageRegistered

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageRegistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageRegistered.__init_from_bytes__(received.to_bytes())
                received = SystemStockageRegistered.__init_from_json__(received.to_json())

        assert received == self.systemStockageRegistered
        assert received.checksum == self.systemStockageRegistered.checksum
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

        target = SystemStockageRegistered(readOnly=False)
        assert target.from_bytes(self.systemStockageRegistered.to_bytes()) == True
        assert target == self.systemStockageRegistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageRegistered.to_dict()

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
            alteredSystemStockageRegistered = SystemStockageRegistered(readOnly=False)
            assert alteredSystemStockageRegistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageRegistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageRegistered.clone(readOnly=False)
        assert clone != self.systemStockageRegistered

        clone._uuid = self.systemStockageRegistered.uuid
        clone._instantiationDatetime = self.systemStockageRegistered.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageRegistered.lastModificationDatetime
        assert clone == self.systemStockageRegistered
        assert self.systemStockageRegistered.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageRegistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageRegistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageRegistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageRegistered.to_dict()) == True
        assert target.checksum == self.systemStockageRegistered.checksum
