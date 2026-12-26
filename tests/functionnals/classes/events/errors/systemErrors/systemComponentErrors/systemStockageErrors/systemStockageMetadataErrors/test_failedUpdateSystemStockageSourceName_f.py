"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageSourceName import *

class Test_failedUpdateSystemStockageSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageSourceName

            attribute:
                failedUpdateSystemStockageSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemStockageSourceName(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateSystemStockageSourceName",
            event="failed update system stockage source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageSourceName",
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
            self.failedUpdateSystemStockageSourceName = self.build_failedUpdateSystemStockageSourceName()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageSourceName.targetId == 55
        assert self.failedUpdateSystemStockageSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageSourceName.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageSourceName.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageSourceName.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageSourceName.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageSourceName.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageSourceName.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageSourceName.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageSourceName.treat() == True
        assert self.failedUpdateSystemStockageSourceName.processed == True
        assert self.failedUpdateSystemStockageSourceName.untreat() == True
        assert self.failedUpdateSystemStockageSourceName.processed == False

        assert self.failedUpdateSystemStockageSourceName.lock() == True
        assert self.failedUpdateSystemStockageSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageSourceName.unlock() == True
        assert self.failedUpdateSystemStockageSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageSourceName
        except FailedUpdateSystemStockageSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(FailedUpdateFolderSourceName):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageSourceName
        assert received.checksum == self.failedUpdateSystemStockageSourceName.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = FailedUpdateSystemStockageSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageSourceName.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageSourceName.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredFailedUpdateSystemStockageSourceName = FailedUpdateSystemStockageSourceName(readOnly=False)
            assert alteredFailedUpdateSystemStockageSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageSourceName

        clone._uuid = self.failedUpdateSystemStockageSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageSourceName.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageSourceName
        assert self.failedUpdateSystemStockageSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageSourceName.checksum
