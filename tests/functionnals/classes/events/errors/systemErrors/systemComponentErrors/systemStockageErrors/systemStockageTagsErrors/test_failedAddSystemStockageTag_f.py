"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedAddSystemStockageTag import *

class Test_failedAddSystemStockageTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddSystemStockageTag

            attribute:
                failedAddSystemStockageTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddSystemStockageTag(self, readOnly: bool = False):
        return FailedAddSystemStockageTag(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedAddSystemStockageTag",
            event="failed add system stockage tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemStockageTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemStockageTag",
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
            self.failedAddSystemStockageTag = self.build_failedAddSystemStockageTag()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddSystemStockageTag.set_target_from_instance(source) == True
        assert self.failedAddSystemStockageTag.targetId == 55
        assert self.failedAddSystemStockageTag.targetClassUuid == source.uuid
        assert self.failedAddSystemStockageTag.targetComponentName == source.componentName
        assert self.failedAddSystemStockageTag.targetComponentType == source.componentType
        assert self.failedAddSystemStockageTag.targetSystemId == source.systemId
        assert self.failedAddSystemStockageTag.targetFolderPath == source.folderPath
        assert self.failedAddSystemStockageTag.targetFolderName == source.folderName
        assert self.failedAddSystemStockageTag.targetFolderSize == source.folderSize
        assert self.failedAddSystemStockageTag.targetFolderFileCount == source.folderFileCount
        assert self.failedAddSystemStockageTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddSystemStockageTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddSystemStockageTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedAddSystemStockageTag.treat() == True
        assert self.failedAddSystemStockageTag.processed == True
        assert self.failedAddSystemStockageTag.untreat() == True
        assert self.failedAddSystemStockageTag.processed == False

        assert self.failedAddSystemStockageTag.lock() == True
        assert self.failedAddSystemStockageTag.set_target_from_instance(source) == False
        assert self.failedAddSystemStockageTag.update({"targetId": 1}) == False
        assert self.failedAddSystemStockageTag.unlock() == True
        assert self.failedAddSystemStockageTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddSystemStockageTag
        except FailedAddSystemStockageTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageTagsError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(SystemStockageError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(SystemStockageEvent):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(FailedAddFolderTag):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(FolderTagsError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(FolderError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(FolderEvent):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(SystemComponentError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(ClassTagsError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(ClassError):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(ClassEvent):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(Error):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(Event):
            raise self.failedAddSystemStockageTag
        with self.assertRaises(Exception):
            raise self.failedAddSystemStockageTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddSystemStockageTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddSystemStockageTag.__init_from_bytes__(received.to_bytes())
                received = FailedAddSystemStockageTag.__init_from_json__(received.to_json())

        assert received == self.failedAddSystemStockageTag
        assert received.checksum == self.failedAddSystemStockageTag.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = FailedAddSystemStockageTag(readOnly=False)
        assert target.from_bytes(self.failedAddSystemStockageTag.to_bytes()) == True
        assert target == self.failedAddSystemStockageTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddSystemStockageTag.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredFailedAddSystemStockageTag = FailedAddSystemStockageTag(readOnly=False)
            assert alteredFailedAddSystemStockageTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddSystemStockageTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddSystemStockageTag.clone(readOnly=False)
        assert clone != self.failedAddSystemStockageTag

        clone._uuid = self.failedAddSystemStockageTag.uuid
        clone._instantiationDatetime = self.failedAddSystemStockageTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddSystemStockageTag.lastModificationDatetime
        assert clone == self.failedAddSystemStockageTag
        assert self.failedAddSystemStockageTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddSystemStockageTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddSystemStockageTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddSystemStockageTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddSystemStockageTag.to_dict()) == True
        assert target.checksum == self.failedAddSystemStockageTag.checksum
