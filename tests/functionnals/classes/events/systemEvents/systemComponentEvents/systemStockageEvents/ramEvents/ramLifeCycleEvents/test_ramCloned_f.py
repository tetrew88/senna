"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCloned import *

class Test_ramCloned_f(unittest.TestCase):
    """
        functional testing class of the RamCloned

            attribute:
                ramCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramCloned(self, readOnly: bool = False):
        return RamCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="ramCloned",
            event="ram cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamCloned",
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
            self.ramCloned = self.build_ramCloned()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramCloned.set_target_from_instance(source) == True
        assert self.ramCloned.targetId == 55
        assert self.ramCloned.targetClassUuid == source.uuid
        assert self.ramCloned.targetComponentName == source.componentName
        assert self.ramCloned.targetComponentType == source.componentType
        assert self.ramCloned.targetSystemId == source.systemId
        assert self.ramCloned.targetFolderPath == ""
        assert self.ramCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramCloned.treat() == True
        assert self.ramCloned.processed == True
        assert self.ramCloned.untreat() == True
        assert self.ramCloned.processed == False

        assert self.ramCloned.lock() == True
        assert self.ramCloned.set_target_from_instance(source) == False
        assert self.ramCloned.update({"targetId": 1}) == False
        assert self.ramCloned.unlock() == True
        assert self.ramCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramCloned
        except RamCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramCloned
        with self.assertRaises(RamEvent):
            raise self.ramCloned
        with self.assertRaises(SystemStockageCloned):
            raise self.ramCloned
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramCloned
        with self.assertRaises(SystemStockageEvent):
            raise self.ramCloned
        with self.assertRaises(FolderCloned):
            raise self.ramCloned
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramCloned
        with self.assertRaises(FolderEvent):
            raise self.ramCloned
        with self.assertRaises(SystemComponentCloned):
            raise self.ramCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramCloned
        with self.assertRaises(SystemComponentEvent):
            raise self.ramCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramCloned
        with self.assertRaises(ClassEvent):
            raise self.ramCloned
        with self.assertRaises(Event):
            raise self.ramCloned
        with self.assertRaises(Exception):
            raise self.ramCloned

    def test_scenario_serialization_pipeline(self):
        received = self.ramCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamCloned.__init_from_bytes__(received.to_bytes())
                received = RamCloned.__init_from_json__(received.to_json())

        assert received == self.ramCloned
        assert received.checksum == self.ramCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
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

        target = RamCloned(readOnly=False)
        assert target.from_bytes(self.ramCloned.to_bytes()) == True
        assert target == self.ramCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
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
            alteredRamCloned = RamCloned(readOnly=False)
            assert alteredRamCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramCloned.clone(readOnly=False)
        assert clone != self.ramCloned

        clone._uuid = self.ramCloned.uuid
        clone._instantiationDatetime = self.ramCloned.instantiationDatetime
        clone._lastModificationDatetime = self.ramCloned.lastModificationDatetime
        assert clone == self.ramCloned
        assert self.ramCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.ramCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramCloned.to_dict()) == True
        assert target.checksum == self.ramCloned.checksum
