"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCloned import *

class Test_systemStockageCloned_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageCloned

            attribute:
                systemStockageCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageCloned(self, readOnly: bool = False):
        return SystemStockageCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="systemStockageCloned",
            event="system stockage cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageCloned",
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
            self.systemStockageCloned = self.build_systemStockageCloned()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageCloned.set_target_from_instance(source) == True
        assert self.systemStockageCloned.targetId == 55
        assert self.systemStockageCloned.targetClassUuid == source.uuid
        assert self.systemStockageCloned.targetComponentName == source.componentName
        assert self.systemStockageCloned.targetComponentType == source.componentType
        assert self.systemStockageCloned.targetSystemId == source.systemId
        assert self.systemStockageCloned.targetFolderPath == source.folderPath
        assert self.systemStockageCloned.targetFolderName == source.folderName
        assert self.systemStockageCloned.targetFolderSize == source.folderSize
        assert self.systemStockageCloned.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageCloned.treat() == True
        assert self.systemStockageCloned.processed == True
        assert self.systemStockageCloned.untreat() == True
        assert self.systemStockageCloned.processed == False

        assert self.systemStockageCloned.lock() == True
        assert self.systemStockageCloned.set_target_from_instance(source) == False
        assert self.systemStockageCloned.update({"targetId": 1}) == False
        assert self.systemStockageCloned.unlock() == True
        assert self.systemStockageCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageCloned
        except SystemStockageCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageCloned
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageCloned
        with self.assertRaises(FolderCloned):
            raise self.systemStockageCloned
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageCloned
        with self.assertRaises(FolderEvent):
            raise self.systemStockageCloned
        with self.assertRaises(SystemComponentCloned):
            raise self.systemStockageCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageCloned
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageCloned
        with self.assertRaises(ClassEvent):
            raise self.systemStockageCloned
        with self.assertRaises(Event):
            raise self.systemStockageCloned
        with self.assertRaises(Exception):
            raise self.systemStockageCloned

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageCloned.__init_from_bytes__(received.to_bytes())
                received = SystemStockageCloned.__init_from_json__(received.to_json())

        assert received == self.systemStockageCloned
        assert received.checksum == self.systemStockageCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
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

        target = SystemStockageCloned(readOnly=False)
        assert target.from_bytes(self.systemStockageCloned.to_bytes()) == True
        assert target == self.systemStockageCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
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
            alteredSystemStockageCloned = SystemStockageCloned(readOnly=False)
            assert alteredSystemStockageCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageCloned.clone(readOnly=False)
        assert clone != self.systemStockageCloned

        clone._uuid = self.systemStockageCloned.uuid
        clone._instantiationDatetime = self.systemStockageCloned.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageCloned.lastModificationDatetime
        assert clone == self.systemStockageCloned
        assert self.systemStockageCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageCloned.to_dict()) == True
        assert target.checksum == self.systemStockageCloned.checksum
