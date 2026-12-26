"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageDescriptionUpdated import *

class Test_systemStockageDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageDescriptionUpdated

            attribute:
                systemStockageDescriptionUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageDescriptionUpdated(self, readOnly: bool = False):
        return SystemStockageDescriptionUpdated(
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
            eventType="systemStockageDescriptionUpdated",
            event="system stockage description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDescriptionUpdated",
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
            self.systemStockageDescriptionUpdated = self.build_systemStockageDescriptionUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageDescriptionUpdated.set_target_from_instance(source) == True
        assert self.systemStockageDescriptionUpdated.targetId == 55
        assert self.systemStockageDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemStockageDescriptionUpdated.targetComponentName == source.componentName
        assert self.systemStockageDescriptionUpdated.targetComponentType == source.componentType
        assert self.systemStockageDescriptionUpdated.targetSystemId == source.systemId
        assert self.systemStockageDescriptionUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageDescriptionUpdated.targetFolderName == source.folderName
        assert self.systemStockageDescriptionUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageDescriptionUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageDescriptionUpdated.treat() == True
        assert self.systemStockageDescriptionUpdated.processed == True
        assert self.systemStockageDescriptionUpdated.untreat() == True
        assert self.systemStockageDescriptionUpdated.processed == False

        assert self.systemStockageDescriptionUpdated.lock() == True
        assert self.systemStockageDescriptionUpdated.set_target_from_instance(source) == False
        assert self.systemStockageDescriptionUpdated.update({"targetId": 1}) == False
        assert self.systemStockageDescriptionUpdated.unlock() == True
        assert self.systemStockageDescriptionUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageDescriptionUpdated
        except SystemStockageDescriptionUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(FolderDescriptionUpdated):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(Event):
            raise self.systemStockageDescriptionUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageDescriptionUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageDescriptionUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageDescriptionUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageDescriptionUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageDescriptionUpdated
        assert received.checksum == self.systemStockageDescriptionUpdated.checksum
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

        target = SystemStockageDescriptionUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageDescriptionUpdated.to_bytes()) == True
        assert target == self.systemStockageDescriptionUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageDescriptionUpdated.to_dict()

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
            alteredSystemStockageDescriptionUpdated = SystemStockageDescriptionUpdated(readOnly=False)
            assert alteredSystemStockageDescriptionUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageDescriptionUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageDescriptionUpdated.clone(readOnly=False)
        assert clone != self.systemStockageDescriptionUpdated

        clone._uuid = self.systemStockageDescriptionUpdated.uuid
        clone._instantiationDatetime = self.systemStockageDescriptionUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageDescriptionUpdated.lastModificationDatetime
        assert clone == self.systemStockageDescriptionUpdated
        assert self.systemStockageDescriptionUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageDescriptionUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageDescriptionUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageDescriptionUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageDescriptionUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageDescriptionUpdated.checksum
