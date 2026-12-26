"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagAdded import *

class Test_ramTagAdded_f(unittest.TestCase):
    """
        functional testing class of the RamTagAdded

            attribute:
                ramTagAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramTagAdded(self, readOnly: bool = False):
        return RamTagAdded(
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
            eventType="ramTagAdded",
            event="ram tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagAdded",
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
            self.ramTagAdded = self.build_ramTagAdded()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramTagAdded.set_target_from_instance(source) == True
        assert self.ramTagAdded.targetId == 55
        assert self.ramTagAdded.targetClassUuid == source.uuid
        assert self.ramTagAdded.targetComponentName == source.componentName
        assert self.ramTagAdded.targetComponentType == source.componentType
        assert self.ramTagAdded.targetSystemId == source.systemId
        assert self.ramTagAdded.targetFolderPath == ""
        assert self.ramTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramTagAdded.treat() == True
        assert self.ramTagAdded.processed == True
        assert self.ramTagAdded.untreat() == True
        assert self.ramTagAdded.processed == False

        assert self.ramTagAdded.lock() == True
        assert self.ramTagAdded.set_target_from_instance(source) == False
        assert self.ramTagAdded.update({"targetId": 1}) == False
        assert self.ramTagAdded.unlock() == True
        assert self.ramTagAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramTagAdded
        except RamTagAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTagsEvent):
            raise self.ramTagAdded
        with self.assertRaises(RamEvent):
            raise self.ramTagAdded
        with self.assertRaises(SystemStockageTagAdded):
            raise self.ramTagAdded
        with self.assertRaises(SystemStockageTagsEvent):
            raise self.ramTagAdded
        with self.assertRaises(SystemStockageEvent):
            raise self.ramTagAdded
        with self.assertRaises(FolderTagAdded):
            raise self.ramTagAdded
        with self.assertRaises(FolderTagsEvent):
            raise self.ramTagAdded
        with self.assertRaises(FolderEvent):
            raise self.ramTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise self.ramTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.ramTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise self.ramTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise self.ramTagAdded
        with self.assertRaises(ClassEvent):
            raise self.ramTagAdded
        with self.assertRaises(Event):
            raise self.ramTagAdded
        with self.assertRaises(Exception):
            raise self.ramTagAdded

    def test_scenario_serialization_pipeline(self):
        received = self.ramTagAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamTagAdded.__init_from_bytes__(received.to_bytes())
                received = RamTagAdded.__init_from_json__(received.to_json())

        assert received == self.ramTagAdded
        assert received.checksum == self.ramTagAdded.checksum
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

        target = RamTagAdded(readOnly=False)
        assert target.from_bytes(self.ramTagAdded.to_bytes()) == True
        assert target == self.ramTagAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramTagAdded.to_dict()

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
            alteredRamTagAdded = RamTagAdded(readOnly=False)
            assert alteredRamTagAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamTagAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramTagAdded.clone(readOnly=False)
        assert clone != self.ramTagAdded

        clone._uuid = self.ramTagAdded.uuid
        clone._instantiationDatetime = self.ramTagAdded.instantiationDatetime
        clone._lastModificationDatetime = self.ramTagAdded.lastModificationDatetime
        assert clone == self.ramTagAdded
        assert self.ramTagAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.ramTagAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamTagAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramTagAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramTagAdded.to_dict()) == True
        assert target.checksum == self.ramTagAdded.checksum
