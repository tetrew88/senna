"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageConformityChecked import *

class Test_systemStockageConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageConformityChecked

            attribute:
                systemStockageConformityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageConformityChecked(self, readOnly: bool = False):
        return SystemStockageConformityChecked(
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
            eventType="systemStockageConformityChecked",
            event="system stockage conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageConformityChecked",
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
            self.systemStockageConformityChecked = self.build_systemStockageConformityChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageConformityChecked.set_target_from_instance(source) == True
        assert self.systemStockageConformityChecked.targetId == 55
        assert self.systemStockageConformityChecked.targetClassUuid == source.uuid
        assert self.systemStockageConformityChecked.targetComponentName == source.componentName
        assert self.systemStockageConformityChecked.targetComponentType == source.componentType
        assert self.systemStockageConformityChecked.targetSystemId == source.systemId
        assert self.systemStockageConformityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageConformityChecked.targetFolderName == source.folderName
        assert self.systemStockageConformityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageConformityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageConformityChecked.treat() == True
        assert self.systemStockageConformityChecked.processed == True
        assert self.systemStockageConformityChecked.untreat() == True
        assert self.systemStockageConformityChecked.processed == False

        assert self.systemStockageConformityChecked.lock() == True
        assert self.systemStockageConformityChecked.set_target_from_instance(source) == False
        assert self.systemStockageConformityChecked.update({"targetId": 1}) == False
        assert self.systemStockageConformityChecked.unlock() == True
        assert self.systemStockageConformityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageConformityChecked
        except SystemStockageConformityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateChanged):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(FolderConformityChecked):
            raise self.systemStockageConformityChecked
        with self.assertRaises(FolderStateChanged):
            raise self.systemStockageConformityChecked
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(FolderEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemStockageConformityChecked
        with self.assertRaises(Event):
            raise self.systemStockageConformityChecked
        with self.assertRaises(Exception):
            raise self.systemStockageConformityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageConformityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageConformityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemStockageConformityChecked.__init_from_json__(received.to_json())

        assert received == self.systemStockageConformityChecked
        assert received.checksum == self.systemStockageConformityChecked.checksum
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

        target = SystemStockageConformityChecked(readOnly=False)
        assert target.from_bytes(self.systemStockageConformityChecked.to_bytes()) == True
        assert target == self.systemStockageConformityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageConformityChecked.to_dict()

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
            alteredSystemStockageConformityChecked = SystemStockageConformityChecked(readOnly=False)
            assert alteredSystemStockageConformityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageConformityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageConformityChecked.clone(readOnly=False)
        assert clone != self.systemStockageConformityChecked

        clone._uuid = self.systemStockageConformityChecked.uuid
        clone._instantiationDatetime = self.systemStockageConformityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageConformityChecked.lastModificationDatetime
        assert clone == self.systemStockageConformityChecked
        assert self.systemStockageConformityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageConformityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageConformityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageConformityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageConformityChecked.to_dict()) == True
        assert target.checksum == self.systemStockageConformityChecked.checksum
