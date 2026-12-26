"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageActivated import *

class Test_systemStockageActivated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageActivated

            attribute:
                systemStockageActivated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageActivated(self, readOnly: bool = False):
        return SystemStockageActivated(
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
            eventType="systemStockageActivated",
            event="system stockage activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageActivated",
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
            self.systemStockageActivated = self.build_systemStockageActivated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageActivated.set_target_from_instance(source) == True
        assert self.systemStockageActivated.targetId == 55
        assert self.systemStockageActivated.targetClassUuid == source.uuid
        assert self.systemStockageActivated.targetComponentName == source.componentName
        assert self.systemStockageActivated.targetComponentType == source.componentType
        assert self.systemStockageActivated.targetSystemId == source.systemId
        assert self.systemStockageActivated.targetFolderPath == source.folderPath
        assert self.systemStockageActivated.targetFolderName == source.folderName
        assert self.systemStockageActivated.targetFolderSize == source.folderSize
        assert self.systemStockageActivated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageActivated.treat() == True
        assert self.systemStockageActivated.processed == True
        assert self.systemStockageActivated.untreat() == True
        assert self.systemStockageActivated.processed == False

        assert self.systemStockageActivated.lock() == True
        assert self.systemStockageActivated.set_target_from_instance(source) == False
        assert self.systemStockageActivated.update({"targetId": 1}) == False
        assert self.systemStockageActivated.unlock() == True
        assert self.systemStockageActivated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageActivated
        except SystemStockageActivated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateChanged):
            raise self.systemStockageActivated
        with self.assertRaises(SystemStockageStateEvent):
            raise self.systemStockageActivated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageActivated
        with self.assertRaises(FolderActivated):
            raise self.systemStockageActivated
        with self.assertRaises(FolderStateChanged):
            raise self.systemStockageActivated
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageActivated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageActivated
        with self.assertRaises(SystemComponentActivated):
            raise self.systemStockageActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemStockageActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageActivated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageActivated
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageActivated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageActivated
        with self.assertRaises(Event):
            raise self.systemStockageActivated
        with self.assertRaises(Exception):
            raise self.systemStockageActivated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageActivated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageActivated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageActivated.__init_from_json__(received.to_json())

        assert received == self.systemStockageActivated
        assert received.checksum == self.systemStockageActivated.checksum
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

        target = SystemStockageActivated(readOnly=False)
        assert target.from_bytes(self.systemStockageActivated.to_bytes()) == True
        assert target == self.systemStockageActivated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageActivated.to_dict()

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
            alteredSystemStockageActivated = SystemStockageActivated(readOnly=False)
            assert alteredSystemStockageActivated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageActivated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageActivated.clone(readOnly=False)
        assert clone != self.systemStockageActivated

        clone._uuid = self.systemStockageActivated.uuid
        clone._instantiationDatetime = self.systemStockageActivated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageActivated.lastModificationDatetime
        assert clone == self.systemStockageActivated
        assert self.systemStockageActivated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageActivated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageActivated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageActivated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageActivated.to_dict()) == True
        assert target.checksum == self.systemStockageActivated.checksum
