"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagRemoved import *

class Test_ramTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the RamTagRemoved

            attribute:
                ramTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramTagRemoved(self, readOnly: bool = False):
        return RamTagRemoved(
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
            eventType="ramTagRemoved",
            event="ram tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagRemoved",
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
            self.ramTagRemoved = self.build_ramTagRemoved()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramTagRemoved.set_target_from_instance(source) == True
        assert self.ramTagRemoved.targetId == 55
        assert self.ramTagRemoved.targetClassUuid == source.uuid
        assert self.ramTagRemoved.targetComponentName == source.componentName
        assert self.ramTagRemoved.targetComponentType == source.componentType
        assert self.ramTagRemoved.targetSystemId == source.systemId
        assert self.ramTagRemoved.targetFolderPath == ""
        assert self.ramTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramTagRemoved.treat() == True
        assert self.ramTagRemoved.processed == True
        assert self.ramTagRemoved.untreat() == True
        assert self.ramTagRemoved.processed == False

        assert self.ramTagRemoved.lock() == True
        assert self.ramTagRemoved.set_target_from_instance(source) == False
        assert self.ramTagRemoved.update({"targetId": 1}) == False
        assert self.ramTagRemoved.unlock() == True
        assert self.ramTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramTagRemoved
        except RamTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTagsEvent):
            raise self.ramTagRemoved
        with self.assertRaises(RamEvent):
            raise self.ramTagRemoved
        with self.assertRaises(SystemStockageTagRemoved):
            raise self.ramTagRemoved
        with self.assertRaises(SystemStockageTagsEvent):
            raise self.ramTagRemoved
        with self.assertRaises(SystemStockageEvent):
            raise self.ramTagRemoved
        with self.assertRaises(FolderTagRemoved):
            raise self.ramTagRemoved
        with self.assertRaises(FolderTagsEvent):
            raise self.ramTagRemoved
        with self.assertRaises(FolderEvent):
            raise self.ramTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise self.ramTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.ramTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise self.ramTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.ramTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.ramTagRemoved
        with self.assertRaises(Event):
            raise self.ramTagRemoved
        with self.assertRaises(Exception):
            raise self.ramTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.ramTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamTagRemoved.__init_from_bytes__(received.to_bytes())
                received = RamTagRemoved.__init_from_json__(received.to_json())

        assert received == self.ramTagRemoved
        assert received.checksum == self.ramTagRemoved.checksum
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

        target = RamTagRemoved(readOnly=False)
        assert target.from_bytes(self.ramTagRemoved.to_bytes()) == True
        assert target == self.ramTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramTagRemoved.to_dict()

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
            alteredRamTagRemoved = RamTagRemoved(readOnly=False)
            assert alteredRamTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramTagRemoved.clone(readOnly=False)
        assert clone != self.ramTagRemoved

        clone._uuid = self.ramTagRemoved.uuid
        clone._instantiationDatetime = self.ramTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.ramTagRemoved.lastModificationDatetime
        assert clone == self.ramTagRemoved
        assert self.ramTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.ramTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramTagRemoved.to_dict()) == True
        assert target.checksum == self.ramTagRemoved.checksum
