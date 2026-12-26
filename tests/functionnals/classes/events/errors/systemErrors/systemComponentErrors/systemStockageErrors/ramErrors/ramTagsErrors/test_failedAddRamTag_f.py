"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedAddRamTag import *

class Test_failedAddRamTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddRamTag

            attribute:
                failedAddRamTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddRamTag(self, readOnly: bool = False):
        return FailedAddRamTag(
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
            eventType="failedAddRamTag",
            event="failed add ram tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddRamTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddRamTag",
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
            self.failedAddRamTag = self.build_failedAddRamTag()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddRamTag.set_target_from_instance(source) == True
        assert self.failedAddRamTag.targetId == 55
        assert self.failedAddRamTag.targetClassUuid == source.uuid
        assert self.failedAddRamTag.targetComponentName == source.componentName
        assert self.failedAddRamTag.targetComponentType == source.componentType
        assert self.failedAddRamTag.targetSystemId == source.systemId
        assert self.failedAddRamTag.targetFolderPath == ""
        assert self.failedAddRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedAddRamTag.treat() == True
        assert self.failedAddRamTag.processed == True
        assert self.failedAddRamTag.untreat() == True
        assert self.failedAddRamTag.processed == False

        assert self.failedAddRamTag.lock() == True
        assert self.failedAddRamTag.set_target_from_instance(source) == False
        assert self.failedAddRamTag.update({"targetId": 1}) == False
        assert self.failedAddRamTag.unlock() == True
        assert self.failedAddRamTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddRamTag
        except FailedAddRamTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTagsError):
            raise self.failedAddRamTag
        with self.assertRaises(RamError):
            raise self.failedAddRamTag
        with self.assertRaises(RamEvent):
            raise self.failedAddRamTag
        with self.assertRaises(FailedAddSystemStockageTag):
            raise self.failedAddRamTag
        with self.assertRaises(SystemStockageTagsError):
            raise self.failedAddRamTag
        with self.assertRaises(SystemStockageError):
            raise self.failedAddRamTag
        with self.assertRaises(SystemStockageEvent):
            raise self.failedAddRamTag
        with self.assertRaises(FailedAddFolderTag):
            raise self.failedAddRamTag
        with self.assertRaises(FolderTagsError):
            raise self.failedAddRamTag
        with self.assertRaises(FolderError):
            raise self.failedAddRamTag
        with self.assertRaises(FolderEvent):
            raise self.failedAddRamTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise self.failedAddRamTag
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedAddRamTag
        with self.assertRaises(SystemComponentError):
            raise self.failedAddRamTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedAddRamTag
        with self.assertRaises(ClassTagsError):
            raise self.failedAddRamTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedAddRamTag
        with self.assertRaises(ClassError):
            raise self.failedAddRamTag
        with self.assertRaises(ClassEvent):
            raise self.failedAddRamTag
        with self.assertRaises(Error):
            raise self.failedAddRamTag
        with self.assertRaises(Event):
            raise self.failedAddRamTag
        with self.assertRaises(Exception):
            raise self.failedAddRamTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddRamTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddRamTag.__init_from_bytes__(received.to_bytes())
                received = FailedAddRamTag.__init_from_json__(received.to_json())

        assert received == self.failedAddRamTag
        assert received.checksum == self.failedAddRamTag.checksum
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

        target = FailedAddRamTag(readOnly=False)
        assert target.from_bytes(self.failedAddRamTag.to_bytes()) == True
        assert target == self.failedAddRamTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddRamTag.to_dict()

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
            alteredFailedAddRamTag = FailedAddRamTag(readOnly=False)
            assert alteredFailedAddRamTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddRamTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddRamTag.clone(readOnly=False)
        assert clone != self.failedAddRamTag

        clone._uuid = self.failedAddRamTag.uuid
        clone._instantiationDatetime = self.failedAddRamTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddRamTag.lastModificationDatetime
        assert clone == self.failedAddRamTag
        assert self.failedAddRamTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddRamTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddRamTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddRamTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddRamTag.to_dict()) == True
        assert target.checksum == self.failedAddRamTag.checksum
