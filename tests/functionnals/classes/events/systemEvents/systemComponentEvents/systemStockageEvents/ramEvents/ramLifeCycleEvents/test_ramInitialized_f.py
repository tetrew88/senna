"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramInitialized import *

class Test_ramInitialized_f(unittest.TestCase):
    """
        functional testing class of the RamInitialized

            attribute:
                ramInitialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramInitialized(self, readOnly: bool = False):
        return RamInitialized(
            id=1,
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
            eventType="ramInitialized",
            event="ram initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInitialized",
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
            self.ramInitialized = self.build_ramInitialized()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramInitialized.set_target_from_instance(source) == True
        assert self.ramInitialized.targetId == 55
        assert self.ramInitialized.targetClassUuid == source.uuid
        assert self.ramInitialized.targetComponentName == source.componentName
        assert self.ramInitialized.targetComponentType == source.componentType
        assert self.ramInitialized.targetSystemId == source.systemId
        assert self.ramInitialized.targetFolderPath == ""
        assert self.ramInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramInitialized.treat() == True
        assert self.ramInitialized.processed == True
        assert self.ramInitialized.untreat() == True
        assert self.ramInitialized.processed == False

        assert self.ramInitialized.lock() == True
        assert self.ramInitialized.set_target_from_instance(source) == False
        assert self.ramInitialized.update({"targetId": 1}) == False
        assert self.ramInitialized.unlock() == True
        assert self.ramInitialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramInitialized
        except RamInitialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramInitialized
        with self.assertRaises(RamEvent):
            raise self.ramInitialized
        with self.assertRaises(SystemStockageInitialized):
            raise self.ramInitialized
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramInitialized
        with self.assertRaises(SystemStockageEvent):
            raise self.ramInitialized
        with self.assertRaises(FolderInitialized):
            raise self.ramInitialized
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramInitialized
        with self.assertRaises(FolderEvent):
            raise self.ramInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise self.ramInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramInitialized
        with self.assertRaises(SystemComponentEvent):
            raise self.ramInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramInitialized
        with self.assertRaises(ClassEvent):
            raise self.ramInitialized
        with self.assertRaises(Event):
            raise self.ramInitialized
        with self.assertRaises(Exception):
            raise self.ramInitialized

    def test_scenario_serialization_pipeline(self):
        received = self.ramInitialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamInitialized.__init_from_bytes__(received.to_bytes())
                received = RamInitialized.__init_from_json__(received.to_json())

        assert received == self.ramInitialized
        assert received.checksum == self.ramInitialized.checksum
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

        target = RamInitialized(readOnly=False)
        assert target.from_bytes(self.ramInitialized.to_bytes()) == True
        assert target == self.ramInitialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramInitialized.to_dict()

        for key, alteredValue in [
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
            alteredRamInitialized = RamInitialized(readOnly=False)
            assert alteredRamInitialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamInitialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramInitialized.clone(readOnly=False)
        assert clone != self.ramInitialized

        clone._uuid = self.ramInitialized.uuid
        clone._instantiationDatetime = self.ramInitialized.instantiationDatetime
        clone._lastModificationDatetime = self.ramInitialized.lastModificationDatetime
        assert clone == self.ramInitialized
        assert self.ramInitialized.diff(clone) == {}

        clone.targetId = 88
        assert self.ramInitialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamInitialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramInitialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramInitialized.to_dict()) == True
        assert target.checksum == self.ramInitialized.checksum
