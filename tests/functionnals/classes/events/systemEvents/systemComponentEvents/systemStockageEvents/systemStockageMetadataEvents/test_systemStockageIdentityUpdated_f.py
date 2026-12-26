"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageIdentityUpdated import *

class Test_systemStockageIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageIdentityUpdated

            attribute:
                systemStockageIdentityUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageIdentityUpdated(self, readOnly: bool = False):
        return SystemStockageIdentityUpdated(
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
            eventType="systemStockageIdentityUpdated",
            event="system stockage identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageIdentityUpdated",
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
            self.systemStockageIdentityUpdated = self.build_systemStockageIdentityUpdated()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemStockageIdentityUpdated.targetId == 55
        assert self.systemStockageIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemStockageIdentityUpdated.targetComponentName == source.componentName
        assert self.systemStockageIdentityUpdated.targetComponentType == source.componentType
        assert self.systemStockageIdentityUpdated.targetSystemId == source.systemId
        assert self.systemStockageIdentityUpdated.targetFolderPath == source.folderPath
        assert self.systemStockageIdentityUpdated.targetFolderName == source.folderName
        assert self.systemStockageIdentityUpdated.targetFolderSize == source.folderSize
        assert self.systemStockageIdentityUpdated.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageIdentityUpdated.treat() == True
        assert self.systemStockageIdentityUpdated.processed == True
        assert self.systemStockageIdentityUpdated.untreat() == True
        assert self.systemStockageIdentityUpdated.processed == False

        assert self.systemStockageIdentityUpdated.lock() == True
        assert self.systemStockageIdentityUpdated.set_target_from_instance(source) == False
        assert self.systemStockageIdentityUpdated.update({"targetId": 1}) == False
        assert self.systemStockageIdentityUpdated.unlock() == True
        assert self.systemStockageIdentityUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageIdentityUpdated
        except SystemStockageIdentityUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(FolderIdentityUpdated):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(FolderEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(Event):
            raise self.systemStockageIdentityUpdated
        with self.assertRaises(Exception):
            raise self.systemStockageIdentityUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageIdentityUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageIdentityUpdated.__init_from_bytes__(received.to_bytes())
                received = SystemStockageIdentityUpdated.__init_from_json__(received.to_json())

        assert received == self.systemStockageIdentityUpdated
        assert received.checksum == self.systemStockageIdentityUpdated.checksum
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

        target = SystemStockageIdentityUpdated(readOnly=False)
        assert target.from_bytes(self.systemStockageIdentityUpdated.to_bytes()) == True
        assert target == self.systemStockageIdentityUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageIdentityUpdated.to_dict()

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
            alteredSystemStockageIdentityUpdated = SystemStockageIdentityUpdated(readOnly=False)
            assert alteredSystemStockageIdentityUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageIdentityUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageIdentityUpdated.clone(readOnly=False)
        assert clone != self.systemStockageIdentityUpdated

        clone._uuid = self.systemStockageIdentityUpdated.uuid
        clone._instantiationDatetime = self.systemStockageIdentityUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageIdentityUpdated.lastModificationDatetime
        assert clone == self.systemStockageIdentityUpdated
        assert self.systemStockageIdentityUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageIdentityUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageIdentityUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageIdentityUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageIdentityUpdated.to_dict()) == True
        assert target.checksum == self.systemStockageIdentityUpdated.checksum
