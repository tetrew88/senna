"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedUpdateRamTags import *

class Test_failedUpdateRamTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamTags

            attribute:
                failedUpdateRamTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateRamTags(self, readOnly: bool = False):
        return FailedUpdateRamTags(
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
            eventType="failedUpdateRamTags",
            event="failed update ram tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamTags",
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
            self.failedUpdateRamTags = self.build_failedUpdateRamTags()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateRamTags.set_target_from_instance(source) == True
        assert self.failedUpdateRamTags.targetId == 55
        assert self.failedUpdateRamTags.targetClassUuid == source.uuid
        assert self.failedUpdateRamTags.targetComponentName == source.componentName
        assert self.failedUpdateRamTags.targetComponentType == source.componentType
        assert self.failedUpdateRamTags.targetSystemId == source.systemId
        assert self.failedUpdateRamTags.targetFolderPath == ""
        assert self.failedUpdateRamTags.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamTags.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamTags.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateRamTags.treat() == True
        assert self.failedUpdateRamTags.processed == True
        assert self.failedUpdateRamTags.untreat() == True
        assert self.failedUpdateRamTags.processed == False

        assert self.failedUpdateRamTags.lock() == True
        assert self.failedUpdateRamTags.set_target_from_instance(source) == False
        assert self.failedUpdateRamTags.update({"targetId": 1}) == False
        assert self.failedUpdateRamTags.unlock() == True
        assert self.failedUpdateRamTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateRamTags
        except FailedUpdateRamTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTagsError):
            raise self.failedUpdateRamTags
        with self.assertRaises(RamError):
            raise self.failedUpdateRamTags
        with self.assertRaises(RamEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(FailedUpdateSystemStockageTags):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemStockageTagsError):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(FailedUpdateFolderTags):
            raise self.failedUpdateRamTags
        with self.assertRaises(FolderTagsError):
            raise self.failedUpdateRamTags
        with self.assertRaises(FolderError):
            raise self.failedUpdateRamTags
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateRamTags
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateRamTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateRamTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateRamTags
        with self.assertRaises(Error):
            raise self.failedUpdateRamTags
        with self.assertRaises(Event):
            raise self.failedUpdateRamTags
        with self.assertRaises(Exception):
            raise self.failedUpdateRamTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateRamTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateRamTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateRamTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateRamTags
        assert received.checksum == self.failedUpdateRamTags.checksum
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

        target = FailedUpdateRamTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateRamTags.to_bytes()) == True
        assert target == self.failedUpdateRamTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateRamTags.to_dict()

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
            alteredFailedUpdateRamTags = FailedUpdateRamTags(readOnly=False)
            assert alteredFailedUpdateRamTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateRamTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateRamTags.clone(readOnly=False)
        assert clone != self.failedUpdateRamTags

        clone._uuid = self.failedUpdateRamTags.uuid
        clone._instantiationDatetime = self.failedUpdateRamTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateRamTags.lastModificationDatetime
        assert clone == self.failedUpdateRamTags
        assert self.failedUpdateRamTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateRamTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateRamTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateRamTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateRamTags.to_dict()) == True
        assert target.checksum == self.failedUpdateRamTags.checksum
