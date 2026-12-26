"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramSaved import *

class Test_ramSaved_f(unittest.TestCase):
    """
        functional testing class of the RamSaved

            attribute:
                ramSaved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramSaved(self, readOnly: bool = False):
        return RamSaved(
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
            eventType="ramSaved",
            event="ram saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSaved",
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
            self.ramSaved = self.build_ramSaved()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramSaved.set_target_from_instance(source) == True
        assert self.ramSaved.targetId == 55
        assert self.ramSaved.targetClassUuid == source.uuid
        assert self.ramSaved.targetComponentName == source.componentName
        assert self.ramSaved.targetComponentType == source.componentType
        assert self.ramSaved.targetSystemId == source.systemId
        assert self.ramSaved.targetFolderPath == ""
        assert self.ramSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramSaved.treat() == True
        assert self.ramSaved.processed == True
        assert self.ramSaved.untreat() == True
        assert self.ramSaved.processed == False

        assert self.ramSaved.lock() == True
        assert self.ramSaved.set_target_from_instance(source) == False
        assert self.ramSaved.update({"targetId": 1}) == False
        assert self.ramSaved.unlock() == True
        assert self.ramSaved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramSaved
        except RamSaved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStorageEvent):
            raise self.ramSaved
        with self.assertRaises(RamEvent):
            raise self.ramSaved
        with self.assertRaises(SystemStockageSaved):
            raise self.ramSaved
        with self.assertRaises(SystemStockageStorageEvent):
            raise self.ramSaved
        with self.assertRaises(SystemStockageEvent):
            raise self.ramSaved
        with self.assertRaises(FolderSaved):
            raise self.ramSaved
        with self.assertRaises(FolderStorageEvent):
            raise self.ramSaved
        with self.assertRaises(FolderEvent):
            raise self.ramSaved
        with self.assertRaises(SystemComponentSaved):
            raise self.ramSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.ramSaved
        with self.assertRaises(SystemComponentEvent):
            raise self.ramSaved
        with self.assertRaises(ClassStorageEvent):
            raise self.ramSaved
        with self.assertRaises(ClassEvent):
            raise self.ramSaved
        with self.assertRaises(Event):
            raise self.ramSaved
        with self.assertRaises(Exception):
            raise self.ramSaved

    def test_scenario_serialization_pipeline(self):
        received = self.ramSaved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamSaved.__init_from_bytes__(received.to_bytes())
                received = RamSaved.__init_from_json__(received.to_json())

        assert received == self.ramSaved
        assert received.checksum == self.ramSaved.checksum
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

        target = RamSaved(readOnly=False)
        assert target.from_bytes(self.ramSaved.to_bytes()) == True
        assert target == self.ramSaved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramSaved.to_dict()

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
            alteredRamSaved = RamSaved(readOnly=False)
            assert alteredRamSaved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamSaved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramSaved.clone(readOnly=False)
        assert clone != self.ramSaved

        clone._uuid = self.ramSaved.uuid
        clone._instantiationDatetime = self.ramSaved.instantiationDatetime
        clone._lastModificationDatetime = self.ramSaved.lastModificationDatetime
        assert clone == self.ramSaved
        assert self.ramSaved.diff(clone) == {}

        clone.targetId = 88
        assert self.ramSaved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamSaved(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramSaved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramSaved.to_dict()) == True
        assert target.checksum == self.ramSaved.checksum
