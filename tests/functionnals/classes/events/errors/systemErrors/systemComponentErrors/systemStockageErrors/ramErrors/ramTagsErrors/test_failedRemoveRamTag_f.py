"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedRemoveRamTag import *

class Test_failedRemoveRamTag_f(unittest.TestCase):
    """
        functional testing class of the FailedRemoveRamTag

            attribute:
                failedRemoveRamTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRemoveRamTag(self, readOnly: bool = False):
        return FailedRemoveRamTag(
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
            eventType="failedRemoveRamTag",
            event="failed remove ram tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveRamTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveRamTag",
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
            self.failedRemoveRamTag = self.build_failedRemoveRamTag()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRemoveRamTag.set_target_from_instance(source) == True
        assert self.failedRemoveRamTag.targetId == 55
        assert self.failedRemoveRamTag.targetClassUuid == source.uuid
        assert self.failedRemoveRamTag.targetComponentName == source.componentName
        assert self.failedRemoveRamTag.targetComponentType == source.componentType
        assert self.failedRemoveRamTag.targetSystemId == source.systemId
        assert self.failedRemoveRamTag.targetFolderPath == ""
        assert self.failedRemoveRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedRemoveRamTag.treat() == True
        assert self.failedRemoveRamTag.processed == True
        assert self.failedRemoveRamTag.untreat() == True
        assert self.failedRemoveRamTag.processed == False

        assert self.failedRemoveRamTag.lock() == True
        assert self.failedRemoveRamTag.set_target_from_instance(source) == False
        assert self.failedRemoveRamTag.update({"targetId": 1}) == False
        assert self.failedRemoveRamTag.unlock() == True
        assert self.failedRemoveRamTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRemoveRamTag
        except FailedRemoveRamTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTagsError):
            raise self.failedRemoveRamTag
        with self.assertRaises(RamError):
            raise self.failedRemoveRamTag
        with self.assertRaises(RamEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(FailedRemoveSystemStockageTag):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemStockageTagsError):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemStockageError):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemStockageEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(FailedRemoveFolderTag):
            raise self.failedRemoveRamTag
        with self.assertRaises(FolderTagsError):
            raise self.failedRemoveRamTag
        with self.assertRaises(FolderError):
            raise self.failedRemoveRamTag
        with self.assertRaises(FolderEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemComponentError):
            raise self.failedRemoveRamTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(ClassTagsError):
            raise self.failedRemoveRamTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(ClassError):
            raise self.failedRemoveRamTag
        with self.assertRaises(ClassEvent):
            raise self.failedRemoveRamTag
        with self.assertRaises(Error):
            raise self.failedRemoveRamTag
        with self.assertRaises(Event):
            raise self.failedRemoveRamTag
        with self.assertRaises(Exception):
            raise self.failedRemoveRamTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedRemoveRamTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRemoveRamTag.__init_from_bytes__(received.to_bytes())
                received = FailedRemoveRamTag.__init_from_json__(received.to_json())

        assert received == self.failedRemoveRamTag
        assert received.checksum == self.failedRemoveRamTag.checksum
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

        target = FailedRemoveRamTag(readOnly=False)
        assert target.from_bytes(self.failedRemoveRamTag.to_bytes()) == True
        assert target == self.failedRemoveRamTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRemoveRamTag.to_dict()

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
            alteredFailedRemoveRamTag = FailedRemoveRamTag(readOnly=False)
            assert alteredFailedRemoveRamTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRemoveRamTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRemoveRamTag.clone(readOnly=False)
        assert clone != self.failedRemoveRamTag

        clone._uuid = self.failedRemoveRamTag.uuid
        clone._instantiationDatetime = self.failedRemoveRamTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedRemoveRamTag.lastModificationDatetime
        assert clone == self.failedRemoveRamTag
        assert self.failedRemoveRamTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRemoveRamTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRemoveRamTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRemoveRamTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRemoveRamTag.to_dict()) == True
        assert target.checksum == self.failedRemoveRamTag.checksum
