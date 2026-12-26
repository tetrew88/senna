"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramEqualityChecked import *

class Test_ramEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the RamEqualityChecked

            attribute:
                ramEqualityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramEqualityChecked(self, readOnly: bool = False):
        return RamEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="ramEqualityChecked",
            event="ram equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamEqualityChecked",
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
            self.ramEqualityChecked = self.build_ramEqualityChecked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramEqualityChecked.set_target_from_instance(source) == True
        assert self.ramEqualityChecked.targetId == 55
        assert self.ramEqualityChecked.targetClassUuid == source.uuid
        assert self.ramEqualityChecked.targetComponentName == source.componentName
        assert self.ramEqualityChecked.targetComponentType == source.componentType
        assert self.ramEqualityChecked.targetSystemId == source.systemId
        assert self.ramEqualityChecked.targetFolderPath == ""
        assert self.ramEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramEqualityChecked.treat() == True
        assert self.ramEqualityChecked.processed == True
        assert self.ramEqualityChecked.untreat() == True
        assert self.ramEqualityChecked.processed == False

        assert self.ramEqualityChecked.lock() == True
        assert self.ramEqualityChecked.set_target_from_instance(source) == False
        assert self.ramEqualityChecked.update({"targetId": 1}) == False
        assert self.ramEqualityChecked.unlock() == True
        assert self.ramEqualityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramEqualityChecked
        except RamEqualityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamComparisonEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(RamEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemStockageEqualityChecked):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemStockageComparisonEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemStockageEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(FolderEqualityChecked):
            raise self.ramEqualityChecked
        with self.assertRaises(FolderComparisonEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(FolderEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(ClassEvent):
            raise self.ramEqualityChecked
        with self.assertRaises(Event):
            raise self.ramEqualityChecked
        with self.assertRaises(Exception):
            raise self.ramEqualityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.ramEqualityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamEqualityChecked.__init_from_bytes__(received.to_bytes())
                received = RamEqualityChecked.__init_from_json__(received.to_json())

        assert received == self.ramEqualityChecked
        assert received.checksum == self.ramEqualityChecked.checksum
        assert received.isEqual == False
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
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

        target = RamEqualityChecked(readOnly=False)
        assert target.from_bytes(self.ramEqualityChecked.to_bytes()) == True
        assert target == self.ramEqualityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramEqualityChecked.to_dict()

        for key, alteredValue in [
            ("isEqual", True),
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
            alteredRamEqualityChecked = RamEqualityChecked(readOnly=False)
            assert alteredRamEqualityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamEqualityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramEqualityChecked.clone(readOnly=False)
        assert clone != self.ramEqualityChecked

        clone._uuid = self.ramEqualityChecked.uuid
        clone._instantiationDatetime = self.ramEqualityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.ramEqualityChecked.lastModificationDatetime
        assert clone == self.ramEqualityChecked
        assert self.ramEqualityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.ramEqualityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamEqualityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramEqualityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramEqualityChecked.to_dict()) == True
        assert target.checksum == self.ramEqualityChecked.checksum
