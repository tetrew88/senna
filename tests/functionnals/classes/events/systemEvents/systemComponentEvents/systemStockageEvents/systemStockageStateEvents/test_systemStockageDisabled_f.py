"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageDisabled import *

class Test_systemStockageDisabled_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageDisabled

            attribute:
                systemStockageDisabled: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageDisabled(self, readOnly: bool = False):
        return SystemStockageDisabled(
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
            eventType="systemStockageDisabled",
            event="system stockage disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDisabled",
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
            self.systemStockageDisabled = self.build_systemStockageDisabled()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageDisabled.set_target_from_instance(source) == True
        assert self.systemStockageDisabled.targetId == 55
        assert self.systemStockageDisabled.targetClassUuid == source.uuid
        assert self.systemStockageDisabled.targetComponentName == source.componentName
        assert self.systemStockageDisabled.targetComponentType == source.componentType
        assert self.systemStockageDisabled.targetSystemId == source.systemId
        assert self.systemStockageDisabled.targetFolderPath == source.folderPath
        assert self.systemStockageDisabled.targetFolderName == source.folderName
        assert self.systemStockageDisabled.targetFolderSize == source.folderSize
        assert self.systemStockageDisabled.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDisabled.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDisabled.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDisabled.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageDisabled.treat() == True
        assert self.systemStockageDisabled.processed == True
        assert self.systemStockageDisabled.untreat() == True
        assert self.systemStockageDisabled.processed == False

        assert self.systemStockageDisabled.lock() == True
        assert self.systemStockageDisabled.set_target_from_instance(source) == False
        assert self.systemStockageDisabled.update({"targetId": 1}) == False
        assert self.systemStockageDisabled.unlock() == True
        assert self.systemStockageDisabled.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageDisabled
        except SystemStockageDisabled as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateChanged):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(FolderDisabled):
            raise self.systemStockageDisabled
        with self.assertRaises(FolderStateChanged):
            raise self.systemStockageDisabled
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(FolderEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(ClassEvent):
            raise self.systemStockageDisabled
        with self.assertRaises(Event):
            raise self.systemStockageDisabled
        with self.assertRaises(Exception):
            raise self.systemStockageDisabled

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageDisabled

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageDisabled.__init_from_bytes__(received.to_bytes())
                received = SystemStockageDisabled.__init_from_json__(received.to_json())

        assert received == self.systemStockageDisabled
        assert received.checksum == self.systemStockageDisabled.checksum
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

        target = SystemStockageDisabled(readOnly=False)
        assert target.from_bytes(self.systemStockageDisabled.to_bytes()) == True
        assert target == self.systemStockageDisabled

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageDisabled.to_dict()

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
            alteredSystemStockageDisabled = SystemStockageDisabled(readOnly=False)
            assert alteredSystemStockageDisabled.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageDisabled.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageDisabled.clone(readOnly=False)
        assert clone != self.systemStockageDisabled

        clone._uuid = self.systemStockageDisabled.uuid
        clone._instantiationDatetime = self.systemStockageDisabled.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageDisabled.lastModificationDatetime
        assert clone == self.systemStockageDisabled
        assert self.systemStockageDisabled.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageDisabled.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageDisabled(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageDisabled.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageDisabled.to_dict()) == True
        assert target.checksum == self.systemStockageDisabled.checksum
