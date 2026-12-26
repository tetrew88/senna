"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUnlocked import *

class Test_systemStockageUnlocked_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageUnlocked

            attribute:
                systemStockageUnlocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageUnlocked(self, readOnly: bool = False):
        return SystemStockageUnlocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageUnlocked",
            event="system stockage unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnlocked",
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
            self.systemStockageUnlocked = self.build_systemStockageUnlocked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageUnlocked.set_target_from_instance(source) == True
        assert self.systemStockageUnlocked.targetId == 55
        assert self.systemStockageUnlocked.targetClassUuid == source.uuid
        assert self.systemStockageUnlocked.targetComponentName == source.componentName
        assert self.systemStockageUnlocked.targetComponentType == source.componentType
        assert self.systemStockageUnlocked.targetSystemId == source.systemId
        assert self.systemStockageUnlocked.targetFolderPath == source.folderPath
        assert self.systemStockageUnlocked.targetFolderName == source.folderName
        assert self.systemStockageUnlocked.targetFolderSize == source.folderSize
        assert self.systemStockageUnlocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageUnlocked.treat() == True
        assert self.systemStockageUnlocked.processed == True
        assert self.systemStockageUnlocked.untreat() == True
        assert self.systemStockageUnlocked.processed == False

        assert self.systemStockageUnlocked.lock() == True
        assert self.systemStockageUnlocked.set_target_from_instance(source) == False
        assert self.systemStockageUnlocked.update({"targetId": 1}) == False
        assert self.systemStockageUnlocked.unlock() == True
        assert self.systemStockageUnlocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageUnlocked
        except SystemStockageUnlocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateChanged):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(FolderUnlocked):
            raise self.systemStockageUnlocked
        with self.assertRaises(FolderStateChanged):
            raise self.systemStockageUnlocked
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(FolderEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(ClassEvent):
            raise self.systemStockageUnlocked
        with self.assertRaises(Event):
            raise self.systemStockageUnlocked
        with self.assertRaises(Exception):
            raise self.systemStockageUnlocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageUnlocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageUnlocked.__init_from_bytes__(received.to_bytes())
                received = SystemStockageUnlocked.__init_from_json__(received.to_json())

        assert received == self.systemStockageUnlocked
        assert received.checksum == self.systemStockageUnlocked.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = SystemStockageUnlocked(readOnly=False)
        assert target.from_bytes(self.systemStockageUnlocked.to_bytes()) == True
        assert target == self.systemStockageUnlocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageUnlocked.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredSystemStockageUnlocked = SystemStockageUnlocked(readOnly=False)
            assert alteredSystemStockageUnlocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageUnlocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageUnlocked.clone(readOnly=False)
        assert clone != self.systemStockageUnlocked

        clone._uuid = self.systemStockageUnlocked.uuid
        clone._instantiationDatetime = self.systemStockageUnlocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageUnlocked.lastModificationDatetime
        assert clone == self.systemStockageUnlocked
        assert self.systemStockageUnlocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageUnlocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageUnlocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageUnlocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageUnlocked.to_dict()) == True
        assert target.checksum == self.systemStockageUnlocked.checksum
