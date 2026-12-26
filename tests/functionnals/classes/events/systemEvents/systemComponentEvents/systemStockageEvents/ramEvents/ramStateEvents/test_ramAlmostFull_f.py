"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import *

class Test_ramAlmostFull_f(unittest.TestCase):
    """
        functional testing class of the RamAlmostFull

            attribute:
                ramAlmostFull: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramAlmostFull(self, readOnly: bool = False):
        return RamAlmostFull(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="ramAlmostFull",
            event="ram almost full",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAlmostFull",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAlmostFull",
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
            self.ramAlmostFull = self.build_ramAlmostFull()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramAlmostFull.set_target_from_instance(source) == True
        assert self.ramAlmostFull.targetId == 55
        assert self.ramAlmostFull.targetClassUuid == source.uuid
        assert self.ramAlmostFull.targetComponentName == source.componentName
        assert self.ramAlmostFull.targetComponentType == source.componentType
        assert self.ramAlmostFull.targetSystemId == source.systemId
        assert self.ramAlmostFull.targetFolderPath == ""
        assert self.ramAlmostFull.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAlmostFull.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAlmostFull.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramAlmostFull.treat() == True
        assert self.ramAlmostFull.processed == True
        assert self.ramAlmostFull.untreat() == True
        assert self.ramAlmostFull.processed == False

        assert self.ramAlmostFull.lock() == True
        assert self.ramAlmostFull.set_target_from_instance(source) == False
        assert self.ramAlmostFull.update({"targetId": 1}) == False
        assert self.ramAlmostFull.unlock() == True
        assert self.ramAlmostFull.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramAlmostFull
        except RamAlmostFull as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateEvent):
            raise self.ramAlmostFull
        with self.assertRaises(RamEvent):
            raise self.ramAlmostFull
        with self.assertRaises(SystemStockageAlmostFull):
            raise self.ramAlmostFull
        with self.assertRaises(SystemStockageStateEvent):
            raise self.ramAlmostFull
        with self.assertRaises(SystemStockageEvent):
            raise self.ramAlmostFull
        with self.assertRaises(FolderStateEvent):
            raise self.ramAlmostFull
        with self.assertRaises(FolderEvent):
            raise self.ramAlmostFull
        with self.assertRaises(SystemComponentStateEvent):
            raise self.ramAlmostFull
        with self.assertRaises(SystemComponentEvent):
            raise self.ramAlmostFull
        with self.assertRaises(ClassStateEvent):
            raise self.ramAlmostFull
        with self.assertRaises(ClassEvent):
            raise self.ramAlmostFull
        with self.assertRaises(Event):
            raise self.ramAlmostFull
        with self.assertRaises(Exception):
            raise self.ramAlmostFull

    def test_scenario_serialization_pipeline(self):
        received = self.ramAlmostFull

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamAlmostFull.__init_from_bytes__(received.to_bytes())
                received = RamAlmostFull.__init_from_json__(received.to_json())

        assert received == self.ramAlmostFull
        assert received.checksum == self.ramAlmostFull.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = RamAlmostFull(readOnly=False)
        assert target.from_bytes(self.ramAlmostFull.to_bytes()) == True
        assert target == self.ramAlmostFull

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramAlmostFull.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredRamAlmostFull = RamAlmostFull(readOnly=False)
            assert alteredRamAlmostFull.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamAlmostFull.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramAlmostFull.clone(readOnly=False)
        assert clone != self.ramAlmostFull

        clone._uuid = self.ramAlmostFull.uuid
        clone._instantiationDatetime = self.ramAlmostFull.instantiationDatetime
        clone._lastModificationDatetime = self.ramAlmostFull.lastModificationDatetime
        assert clone == self.ramAlmostFull
        assert self.ramAlmostFull.diff(clone) == {}

        clone.targetId = 88
        assert self.ramAlmostFull.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamAlmostFull(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramAlmostFull.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramAlmostFull.to_dict()) == True
        assert target.checksum == self.ramAlmostFull.checksum
