"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveResetted import *

class Test_ramTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the RamTimeToLiveResetted

            attribute:
                ramTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramTimeToLiveResetted(self, readOnly: bool = False):
        return RamTimeToLiveResetted(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="ramTimeToLiveResetted",
            event="ram time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTimeToLiveResetted",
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
            self.ramTimeToLiveResetted = self.build_ramTimeToLiveResetted()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.ramTimeToLiveResetted.targetId == 55
        assert self.ramTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.ramTimeToLiveResetted.targetComponentName == source.componentName
        assert self.ramTimeToLiveResetted.targetComponentType == source.componentType
        assert self.ramTimeToLiveResetted.targetSystemId == source.systemId
        assert self.ramTimeToLiveResetted.targetFolderPath == ""
        assert self.ramTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramTimeToLiveResetted.treat() == True
        assert self.ramTimeToLiveResetted.processed == True
        assert self.ramTimeToLiveResetted.untreat() == True
        assert self.ramTimeToLiveResetted.processed == False

        assert self.ramTimeToLiveResetted.lock() == True
        assert self.ramTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.ramTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.ramTimeToLiveResetted.unlock() == True
        assert self.ramTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramTimeToLiveResetted
        except RamTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamTimeToLiveUpdated):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(RamEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemStockageTimeToLiveResetted):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemStockageEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveResetted):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(FolderEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.ramTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.ramTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.ramTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = RamTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.ramTimeToLiveResetted
        assert received.checksum == self.ramTimeToLiveResetted.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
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

        target = RamTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.ramTimeToLiveResetted.to_bytes()) == True
        assert target == self.ramTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramTimeToLiveResetted.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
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
            alteredRamTimeToLiveResetted = RamTimeToLiveResetted(readOnly=False)
            assert alteredRamTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.ramTimeToLiveResetted

        clone._uuid = self.ramTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.ramTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.ramTimeToLiveResetted.lastModificationDatetime
        assert clone == self.ramTimeToLiveResetted
        assert self.ramTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.ramTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.ramTimeToLiveResetted.checksum
