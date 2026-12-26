"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageLocked import *

class Test_systemStockageLocked_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageLocked

            attribute:
                systemStockageLocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageLocked(self, readOnly: bool = False):
        return SystemStockageLocked(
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
            eventType="systemStockageLocked",
            event="system stockage locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLocked",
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
            self.systemStockageLocked = self.build_systemStockageLocked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageLocked.set_target_from_instance(source) == True
        assert self.systemStockageLocked.targetId == 55
        assert self.systemStockageLocked.targetClassUuid == source.uuid
        assert self.systemStockageLocked.targetComponentName == source.componentName
        assert self.systemStockageLocked.targetComponentType == source.componentType
        assert self.systemStockageLocked.targetSystemId == source.systemId
        assert self.systemStockageLocked.targetFolderPath == source.folderPath
        assert self.systemStockageLocked.targetFolderName == source.folderName
        assert self.systemStockageLocked.targetFolderSize == source.folderSize
        assert self.systemStockageLocked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageLocked.treat() == True
        assert self.systemStockageLocked.processed == True
        assert self.systemStockageLocked.untreat() == True
        assert self.systemStockageLocked.processed == False

        assert self.systemStockageLocked.lock() == True
        assert self.systemStockageLocked.set_target_from_instance(source) == False
        assert self.systemStockageLocked.update({"targetId": 1}) == False
        assert self.systemStockageLocked.unlock() == True
        assert self.systemStockageLocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageLocked
        except SystemStockageLocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateChanged):
            raise self.systemStockageLocked
        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageLocked
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageLocked
        with self.assertRaises(FolderLocked):
            raise self.systemStockageLocked
        with self.assertRaises(FolderStateChanged):
            raise self.systemStockageLocked
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageLocked
        with self.assertRaises(FolderEvent):
            raise self.systemStockageLocked
        with self.assertRaises(SystemComponentLocked):
            raise self.systemStockageLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemStockageLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageLocked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageLocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageLocked
        with self.assertRaises(ClassEvent):
            raise self.systemStockageLocked
        with self.assertRaises(Event):
            raise self.systemStockageLocked
        with self.assertRaises(Exception):
            raise self.systemStockageLocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageLocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageLocked.__init_from_bytes__(received.to_bytes())
                received = SystemStockageLocked.__init_from_json__(received.to_json())

        assert received == self.systemStockageLocked
        assert received.checksum == self.systemStockageLocked.checksum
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

        target = SystemStockageLocked(readOnly=False)
        assert target.from_bytes(self.systemStockageLocked.to_bytes()) == True
        assert target == self.systemStockageLocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageLocked.to_dict()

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
            alteredSystemStockageLocked = SystemStockageLocked(readOnly=False)
            assert alteredSystemStockageLocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageLocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageLocked.clone(readOnly=False)
        assert clone != self.systemStockageLocked

        clone._uuid = self.systemStockageLocked.uuid
        clone._instantiationDatetime = self.systemStockageLocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageLocked.lastModificationDatetime
        assert clone == self.systemStockageLocked
        assert self.systemStockageLocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageLocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageLocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageLocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageLocked.to_dict()) == True
        assert target.checksum == self.systemStockageLocked.checksum
