"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamExtraData import *

class Test_failedUpdateRamExtraData_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamExtraData

            attribute:
                failedUpdateRamExtraData: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateRamExtraData(self, readOnly: bool = False):
        return FailedUpdateRamExtraData(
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
            eventType="failedUpdateRamExtraData",
            event="failed update ram extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamExtraData",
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
            self.failedUpdateRamExtraData = self.build_failedUpdateRamExtraData()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateRamExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateRamExtraData.targetId == 55
        assert self.failedUpdateRamExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateRamExtraData.targetComponentName == source.componentName
        assert self.failedUpdateRamExtraData.targetComponentType == source.componentType
        assert self.failedUpdateRamExtraData.targetSystemId == source.systemId
        assert self.failedUpdateRamExtraData.targetFolderPath == ""
        assert self.failedUpdateRamExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateRamExtraData.treat() == True
        assert self.failedUpdateRamExtraData.processed == True
        assert self.failedUpdateRamExtraData.untreat() == True
        assert self.failedUpdateRamExtraData.processed == False

        assert self.failedUpdateRamExtraData.lock() == True
        assert self.failedUpdateRamExtraData.set_target_from_instance(source) == False
        assert self.failedUpdateRamExtraData.update({"targetId": 1}) == False
        assert self.failedUpdateRamExtraData.unlock() == True
        assert self.failedUpdateRamExtraData.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateRamExtraData
        except FailedUpdateRamExtraData as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamMetadataError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(RamError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(RamEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FailedUpdateSystemStockageExtraData):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FailedUpdateFolderExtraData):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FolderError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(ClassError):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(Error):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(Event):
            raise self.failedUpdateRamExtraData
        with self.assertRaises(Exception):
            raise self.failedUpdateRamExtraData

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateRamExtraData

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateRamExtraData.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateRamExtraData.__init_from_json__(received.to_json())

        assert received == self.failedUpdateRamExtraData
        assert received.checksum == self.failedUpdateRamExtraData.checksum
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

        target = FailedUpdateRamExtraData(readOnly=False)
        assert target.from_bytes(self.failedUpdateRamExtraData.to_bytes()) == True
        assert target == self.failedUpdateRamExtraData

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateRamExtraData.to_dict()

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
            alteredFailedUpdateRamExtraData = FailedUpdateRamExtraData(readOnly=False)
            assert alteredFailedUpdateRamExtraData.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateRamExtraData.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateRamExtraData.clone(readOnly=False)
        assert clone != self.failedUpdateRamExtraData

        clone._uuid = self.failedUpdateRamExtraData.uuid
        clone._instantiationDatetime = self.failedUpdateRamExtraData.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateRamExtraData.lastModificationDatetime
        assert clone == self.failedUpdateRamExtraData
        assert self.failedUpdateRamExtraData.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateRamExtraData.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateRamExtraData(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateRamExtraData.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateRamExtraData.to_dict()) == True
        assert target.checksum == self.failedUpdateRamExtraData.checksum
