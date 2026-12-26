"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCreated import *

class Test_ramCreated_f(unittest.TestCase):
    """
        functional testing class of the RamCreated

            attribute:
                ramCreated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramCreated(self, readOnly: bool = False):
        return RamCreated(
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
            eventType="ramCreated",
            event="ram created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamCreated",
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
            self.ramCreated = self.build_ramCreated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramCreated.set_target_from_instance(source) == True
        assert self.ramCreated.targetId == 55
        assert self.ramCreated.targetClassUuid == source.uuid
        assert self.ramCreated.targetComponentName == source.componentName
        assert self.ramCreated.targetComponentType == source.componentType
        assert self.ramCreated.targetSystemId == source.systemId
        assert self.ramCreated.targetFolderPath == ""
        assert self.ramCreated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCreated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCreated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramCreated.treat() == True
        assert self.ramCreated.processed == True
        assert self.ramCreated.untreat() == True
        assert self.ramCreated.processed == False

        assert self.ramCreated.lock() == True
        assert self.ramCreated.set_target_from_instance(source) == False
        assert self.ramCreated.update({"targetId": 1}) == False
        assert self.ramCreated.unlock() == True
        assert self.ramCreated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramCreated
        except RamCreated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramCreated
        with self.assertRaises(RamEvent):
            raise self.ramCreated
        with self.assertRaises(SystemStockageCreated):
            raise self.ramCreated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramCreated
        with self.assertRaises(SystemStockageEvent):
            raise self.ramCreated
        with self.assertRaises(FolderCreated):
            raise self.ramCreated
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramCreated
        with self.assertRaises(FolderEvent):
            raise self.ramCreated
        with self.assertRaises(SystemComponentCreated):
            raise self.ramCreated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramCreated
        with self.assertRaises(SystemComponentEvent):
            raise self.ramCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramCreated
        with self.assertRaises(ClassEvent):
            raise self.ramCreated
        with self.assertRaises(Event):
            raise self.ramCreated
        with self.assertRaises(Exception):
            raise self.ramCreated

    def test_scenario_serialization_pipeline(self):
        received = self.ramCreated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamCreated.__init_from_bytes__(received.to_bytes())
                received = RamCreated.__init_from_json__(received.to_json())

        assert received == self.ramCreated
        assert received.checksum == self.ramCreated.checksum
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

        target = RamCreated(readOnly=False)
        assert target.from_bytes(self.ramCreated.to_bytes()) == True
        assert target == self.ramCreated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramCreated.to_dict()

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
            alteredRamCreated = RamCreated(readOnly=False)
            assert alteredRamCreated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamCreated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramCreated.clone(readOnly=False)
        assert clone != self.ramCreated

        clone._uuid = self.ramCreated.uuid
        clone._instantiationDatetime = self.ramCreated.instantiationDatetime
        clone._lastModificationDatetime = self.ramCreated.lastModificationDatetime
        assert clone == self.ramCreated
        assert self.ramCreated.diff(clone) == {}

        clone.targetId = 88
        assert self.ramCreated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamCreated(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramCreated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramCreated.to_dict()) == True
        assert target.checksum == self.ramCreated.checksum
