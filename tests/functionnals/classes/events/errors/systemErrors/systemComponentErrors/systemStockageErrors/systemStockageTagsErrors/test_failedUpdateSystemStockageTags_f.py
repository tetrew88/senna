"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedUpdateSystemStockageTags import *

class Test_failedUpdateSystemStockageTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageTags

            attribute:
                failedUpdateSystemStockageTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemStockageTags(self, readOnly: bool = False):
        return FailedUpdateSystemStockageTags(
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
            eventType="failedUpdateSystemStockageTags",
            event="failed update system stockage tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageTags",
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
            self.failedUpdateSystemStockageTags = self.build_failedUpdateSystemStockageTags()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemStockageTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemStockageTags.targetId == 55
        assert self.failedUpdateSystemStockageTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemStockageTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemStockageTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemStockageTags.targetSystemId == source.systemId
        assert self.failedUpdateSystemStockageTags.targetFolderPath == source.folderPath
        assert self.failedUpdateSystemStockageTags.targetFolderName == source.folderName
        assert self.failedUpdateSystemStockageTags.targetFolderSize == source.folderSize
        assert self.failedUpdateSystemStockageTags.targetFolderFileCount == source.folderFileCount
        assert self.failedUpdateSystemStockageTags.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateSystemStockageTags.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateSystemStockageTags.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateSystemStockageTags.treat() == True
        assert self.failedUpdateSystemStockageTags.processed == True
        assert self.failedUpdateSystemStockageTags.untreat() == True
        assert self.failedUpdateSystemStockageTags.processed == False

        assert self.failedUpdateSystemStockageTags.lock() == True
        assert self.failedUpdateSystemStockageTags.set_target_from_instance(source) == False
        assert self.failedUpdateSystemStockageTags.update({"targetId": 1}) == False
        assert self.failedUpdateSystemStockageTags.unlock() == True
        assert self.failedUpdateSystemStockageTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemStockageTags
        except FailedUpdateSystemStockageTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageTagsError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(FailedUpdateFolderTags):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(FolderTagsError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(FolderError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(Error):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(Event):
            raise self.failedUpdateSystemStockageTags
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemStockageTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemStockageTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemStockageTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemStockageTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemStockageTags
        assert received.checksum == self.failedUpdateSystemStockageTags.checksum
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

        target = FailedUpdateSystemStockageTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemStockageTags.to_bytes()) == True
        assert target == self.failedUpdateSystemStockageTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemStockageTags.to_dict()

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
            alteredFailedUpdateSystemStockageTags = FailedUpdateSystemStockageTags(readOnly=False)
            assert alteredFailedUpdateSystemStockageTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemStockageTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemStockageTags.clone(readOnly=False)
        assert clone != self.failedUpdateSystemStockageTags

        clone._uuid = self.failedUpdateSystemStockageTags.uuid
        clone._instantiationDatetime = self.failedUpdateSystemStockageTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemStockageTags.lastModificationDatetime
        assert clone == self.failedUpdateSystemStockageTags
        assert self.failedUpdateSystemStockageTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemStockageTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemStockageTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemStockageTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemStockageTags.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemStockageTags.checksum
