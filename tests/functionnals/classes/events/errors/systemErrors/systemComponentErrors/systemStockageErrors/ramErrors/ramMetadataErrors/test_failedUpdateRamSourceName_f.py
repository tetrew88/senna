"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamSourceName import *

class Test_failedUpdateRamSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamSourceName

            attribute:
                failedUpdateRamSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateRamSourceName(self, readOnly: bool = False):
        return FailedUpdateRamSourceName(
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
            eventType="failedUpdateRamSourceName",
            event="failed update ram source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamSourceName",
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
            self.failedUpdateRamSourceName = self.build_failedUpdateRamSourceName()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateRamSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateRamSourceName.targetId == 55
        assert self.failedUpdateRamSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateRamSourceName.targetComponentName == source.componentName
        assert self.failedUpdateRamSourceName.targetComponentType == source.componentType
        assert self.failedUpdateRamSourceName.targetSystemId == source.systemId
        assert self.failedUpdateRamSourceName.targetFolderPath == ""
        assert self.failedUpdateRamSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateRamSourceName.treat() == True
        assert self.failedUpdateRamSourceName.processed == True
        assert self.failedUpdateRamSourceName.untreat() == True
        assert self.failedUpdateRamSourceName.processed == False

        assert self.failedUpdateRamSourceName.lock() == True
        assert self.failedUpdateRamSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateRamSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateRamSourceName.unlock() == True
        assert self.failedUpdateRamSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateRamSourceName
        except FailedUpdateRamSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamMetadataError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(RamError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(RamEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FailedUpdateSystemStockageSourceName):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FailedUpdateFolderSourceName):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FolderError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateRamSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateRamSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateRamSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateRamSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateRamSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateRamSourceName
        assert received.checksum == self.failedUpdateRamSourceName.checksum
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

        target = FailedUpdateRamSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateRamSourceName.to_bytes()) == True
        assert target == self.failedUpdateRamSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateRamSourceName.to_dict()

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
            alteredFailedUpdateRamSourceName = FailedUpdateRamSourceName(readOnly=False)
            assert alteredFailedUpdateRamSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateRamSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateRamSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateRamSourceName

        clone._uuid = self.failedUpdateRamSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateRamSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateRamSourceName.lastModificationDatetime
        assert clone == self.failedUpdateRamSourceName
        assert self.failedUpdateRamSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateRamSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateRamSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateRamSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateRamSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateRamSourceName.checksum
