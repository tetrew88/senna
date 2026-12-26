"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageExtraDataUpdated import *

class Test_systemStockageExtraDataUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageExtraDataUpdated

            attribute:
                systemStockageExtraDataUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageExtraDataUpdated(self, readOnly: bool = False):
        return SystemStockageExtraDataUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="systemStockageExtraDataUpdated",
            event="system stockage extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageExtraDataUpdated",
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
            self.systemStockageExtraDataUpdated = self.build_systemStockageExtraDataUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemStockageExtraDataUpdated.targetId == 55
        assert self.systemStockageExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemStockageExtraDataUpdated.targetComponentName == source.componentName
        assert self.systemStockageExtraDataUpdated.targetComponentType == source.componentType
        assert self.systemStockageExtraDataUpdated.targetSystemId == source.systemId
        assert self.systemStockageExtraDataUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageExtraDataUpdated.targetFolderName == source.folderName
        assert self.systemStockageExtraDataUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageExtraDataUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageExtraDataUpdated.treat() == True
        assert self.systemStockageExtraDataUpdated.processed == True
        assert self.systemStockageExtraDataUpdated.untreat() == True
        assert self.systemStockageExtraDataUpdated.processed == False

        assert self.systemStockageExtraDataUpdated.lock() == True
        assert self.systemStockageExtraDataUpdated.set_target_from_instance(source) == False
        assert self.systemStockageExtraDataUpdated.update({"targetId": 1}) == False
        assert self.systemStockageExtraDataUpdated.unlock() == True
        assert self.systemStockageExtraDataUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageExtraDataUpdated
        except SystemStockageExtraDataUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(FolderExtraDataUpdated):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(Event):
            raise self.systemStockageExtraDataUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageExtraDataUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageExtraDataUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageExtraDataUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageExtraDataUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageExtraDataUpdated
        assert received.checksum == self.systemStockageExtraDataUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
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

        target = SystemStockageExtraDataUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageExtraDataUpdated.to_bytes()) == True
        assert target == self.systemStockageExtraDataUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageExtraDataUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
            alteredSystemStockageExtraDataUpdated = SystemStockageExtraDataUpdated(readOnly=False)
            assert alteredSystemStockageExtraDataUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageExtraDataUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageExtraDataUpdated.clone(readOnly=False)
        assert clone != self.systemStockageExtraDataUpdated

        clone._uuid = self.systemStockageExtraDataUpdated.uuid
        clone._instantiationDatetime = self.systemStockageExtraDataUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageExtraDataUpdated.lastModificationDatetime
        assert clone == self.systemStockageExtraDataUpdated
        assert self.systemStockageExtraDataUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageExtraDataUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageExtraDataUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageExtraDataUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageExtraDataUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageExtraDataUpdated.checksum
