"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageIdentity import *

class Test_failedUpdateSystemStockageIdentity_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageIdentity

            attribute:
                failedUpdateSystemStockageIdentity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemStockageIdentity(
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
            eventType="failedUpdateSystemStockageIdentity",
            event="failed update system stockage identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageIdentity",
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
            self.failedUpdateSystemStockageIdentity = self.build_failedUpdateSystemStockageIdentity()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageIdentity.targetId == 55
        assert self.failedUpdateSystemStockageIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageIdentity.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageIdentity.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageIdentity.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageIdentity.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageIdentity.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageIdentity.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageIdentity.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageIdentity.treat() == True
        assert self.failedUpdateSystemStockageIdentity.processed == True
        assert self.failedUpdateSystemStockageIdentity.untreat() == True
        assert self.failedUpdateSystemStockageIdentity.processed == False

        assert self.failedUpdateSystemStockageIdentity.lock() == True
        assert self.failedUpdateSystemStockageIdentity.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageIdentity.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageIdentity.unlock() == True
        assert self.failedUpdateSystemStockageIdentity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageIdentity
        except FailedUpdateSystemStockageIdentity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageMetadataError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(FailedUpdateFolderIdentity):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(FolderMetadataError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageIdentity
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageIdentity

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageIdentity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageIdentity.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageIdentity.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageIdentity
        assert received.checksum == self.failedUpdateSystemStockageIdentity.checksum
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

        target = FailedUpdateSystemStockageIdentity(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageIdentity.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageIdentity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageIdentity.to_dict()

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
            alteredFailedUpdateSystemStockageIdentity = FailedUpdateSystemStockageIdentity(readOnly=False)
            assert alteredFailedUpdateSystemStockageIdentity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageIdentity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageIdentity.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageIdentity

        clone._uuid = self.failedUpdateSystemStockageIdentity.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageIdentity.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageIdentity.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageIdentity
        assert self.failedUpdateSystemStockageIdentity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageIdentity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageIdentity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageIdentity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageIdentity.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageIdentity.checksum
