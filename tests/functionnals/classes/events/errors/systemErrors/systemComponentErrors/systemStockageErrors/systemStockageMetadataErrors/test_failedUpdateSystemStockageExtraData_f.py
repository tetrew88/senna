"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageExtraData import *

class Test_failedUpdateSystemStockageExtraData_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageExtraData

            attribute:
                failedUpdateSystemStockageExtraData: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageExtraData(self, readOnly: bool = False):
        return FailedUpdateSystemStockageExtraData(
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
            eventType="failedUpdateSystemStockageExtraData",
            event="failed update system stockage extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageExtraData",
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
            self.failedUpdateSystemStockageExtraData = self.build_failedUpdateSystemStockageExtraData()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageExtraData.targetId == 55
        assert self.failedUpdateSystemStockageExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageExtraData.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageExtraData.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageExtraData.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageExtraData.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageExtraData.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageExtraData.treat() == True
        assert self.failedUpdateSystemStockageExtraData.processed == True
        assert self.failedUpdateSystemStockageExtraData.untreat() == True
        assert self.failedUpdateSystemStockageExtraData.processed == False

        assert self.failedUpdateSystemStockageExtraData.lock() == True
        assert self.failedUpdateSystemStockageExtraData.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageExtraData.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageExtraData.unlock() == True
        assert self.failedUpdateSystemStockageExtraData.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageExtraData
        except FailedUpdateSystemStockageExtraData as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(FailedUpdateFolderExtraData):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageExtraData
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageExtraData

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageExtraData

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageExtraData.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageExtraData.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageExtraData
        assert received.checksum == self.failedUpdateSystemStockageExtraData.checksum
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

        target = FailedUpdateSystemStockageExtraData(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageExtraData.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageExtraData

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageExtraData.to_dict()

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
            alteredFailedUpdateSystemStockageExtraData = FailedUpdateSystemStockageExtraData(readOnly=False)
            assert alteredFailedUpdateSystemStockageExtraData.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageExtraData.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageExtraData.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageExtraData

        clone._uuid = self.failedUpdateSystemStockageExtraData.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageExtraData.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageExtraData.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageExtraData
        assert self.failedUpdateSystemStockageExtraData.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageExtraData.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageExtraData(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageExtraData.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageExtraData.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageExtraData.checksum
