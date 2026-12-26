"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageExpired import *

class Test_systemStockageExpired_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageExpired

            attribute:
                systemStockageExpired: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageExpired(self, readOnly: bool = False):
        return SystemStockageExpired(
            id=1,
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
            eventType="systemStockageExpired",
            event="system stockage expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExpired",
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
            self.systemStockageExpired = self.build_systemStockageExpired()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageExpired.set_target_from_instance(source) == True
        assert self.systemStockageExpired.targetId == 55
        assert self.systemStockageExpired.targetClassUuid == source.uuid
        assert self.systemStockageExpired.targetComponentName == source.componentName
        assert self.systemStockageExpired.targetComponentType == source.componentType
        assert self.systemStockageExpired.targetSystemId == source.systemId
        assert self.systemStockageExpired.targetFolderPath == source.folderPath
        assert self.systemStockageExpired.targetFolderName == source.folderName
        assert self.systemStockageExpired.targetFolderSize == source.folderSize
        assert self.systemStockageExpired.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageExpired.treat() == True
        assert self.systemStockageExpired.processed == True
        assert self.systemStockageExpired.untreat() == True
        assert self.systemStockageExpired.processed == False

        assert self.systemStockageExpired.lock() == True
        assert self.systemStockageExpired.set_target_from_instance(source) == False
        assert self.systemStockageExpired.update({"targetId": 1}) == False
        assert self.systemStockageExpired.unlock() == True
        assert self.systemStockageExpired.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageExpired
        except SystemStockageExpired as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.systemStockageExpired
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageExpired
        with self.assertRaises(FolderExpired):
            raise self.systemStockageExpired
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.systemStockageExpired
        with self.assertRaises(FolderEvent):
            raise self.systemStockageExpired
        with self.assertRaises(SystemComponentExpired):
            raise self.systemStockageExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemStockageExpired
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemStockageExpired
        with self.assertRaises(ClassEvent):
            raise self.systemStockageExpired
        with self.assertRaises(Event):
            raise self.systemStockageExpired
        with self.assertRaises(Exception):
            raise self.systemStockageExpired

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageExpired

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageExpired.__init_from_bytes__(received.to_bytes())
                received = SystemStockageExpired.__init_from_json__(received.to_json())

        assert received == self.systemStockageExpired
        assert received.checksum == self.systemStockageExpired.checksum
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

        target = SystemStockageExpired(readOnly=False)
        assert target.from_bytes(self.systemStockageExpired.to_bytes()) == True
        assert target == self.systemStockageExpired

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageExpired.to_dict()

        for key, alteredValue in [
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
            alteredSystemStockageExpired = SystemStockageExpired(readOnly=False)
            assert alteredSystemStockageExpired.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageExpired.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageExpired.clone(readOnly=False)
        assert clone != self.systemStockageExpired

        clone._uuid = self.systemStockageExpired.uuid
        clone._instantiationDatetime = self.systemStockageExpired.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageExpired.lastModificationDatetime
        assert clone == self.systemStockageExpired
        assert self.systemStockageExpired.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageExpired.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageExpired(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageExpired.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageExpired.to_dict()) == True
        assert target.checksum == self.systemStockageExpired.checksum
