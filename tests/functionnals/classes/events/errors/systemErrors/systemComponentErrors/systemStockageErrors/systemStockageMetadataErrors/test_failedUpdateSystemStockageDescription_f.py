"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *

class Test_failedUpdateSystemStockageDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageDescription

            attribute:
                failedUpdateSystemStockageDescription: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageDescription(self, readOnly: bool = False):
        return FailedUpdateSystemStockageDescription(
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
            eventType="failedUpdateSystemStockageDescription",
            event="failed update system stockage description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageDescription",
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
            self.failedUpdateSystemStockageDescription = self.build_failedUpdateSystemStockageDescription()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageDescription.targetId == 55
        assert self.failedUpdateSystemStockageDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageDescription.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageDescription.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageDescription.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageDescription.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageDescription.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageDescription.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageDescription.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageDescription.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageDescription.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageDescription.treat() == True
        assert self.failedUpdateSystemStockageDescription.processed == True
        assert self.failedUpdateSystemStockageDescription.untreat() == True
        assert self.failedUpdateSystemStockageDescription.processed == False

        assert self.failedUpdateSystemStockageDescription.lock() == True
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageDescription.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageDescription.unlock() == True
        assert self.failedUpdateSystemStockageDescription.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageDescription
        except FailedUpdateSystemStockageDescription as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(FailedUpdateFolderDescription):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageDescription
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageDescription

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageDescription

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageDescription.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageDescription.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageDescription
        assert received.checksum == self.failedUpdateSystemStockageDescription.checksum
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

        target = FailedUpdateSystemStockageDescription(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageDescription.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageDescription

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageDescription.to_dict()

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
            alteredFailedUpdateSystemStockageDescription = FailedUpdateSystemStockageDescription(readOnly=False)
            assert alteredFailedUpdateSystemStockageDescription.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageDescription.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageDescription.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageDescription

        clone._uuid = self.failedUpdateSystemStockageDescription.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageDescription.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageDescription.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageDescription
        assert self.failedUpdateSystemStockageDescription.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageDescription.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageDescription(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageDescription.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageDescription.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageDescription.checksum
