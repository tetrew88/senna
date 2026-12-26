"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramUpdated import *

class Test_ramUpdated_f(unittest.TestCase):
    """
        functional testing class of the RamUpdated

            attribute:
                ramUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramUpdated(self, readOnly: bool = False):
        return RamUpdated(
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
            eventType="ramUpdated",
            event="ram updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUpdated",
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
            self.ramUpdated = self.build_ramUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramUpdated.set_target_from_instance(source) == True
        assert self.ramUpdated.targetId == 55
        assert self.ramUpdated.targetClassUuid == source.uuid
        assert self.ramUpdated.targetComponentName == source.componentName
        assert self.ramUpdated.targetComponentType == source.componentType
        assert self.ramUpdated.targetSystemId == source.systemId
        assert self.ramUpdated.targetFolderPath == ""
        assert self.ramUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramUpdated.treat() == True
        assert self.ramUpdated.processed == True
        assert self.ramUpdated.untreat() == True
        assert self.ramUpdated.processed == False

        assert self.ramUpdated.lock() == True
        assert self.ramUpdated.set_target_from_instance(source) == False
        assert self.ramUpdated.update({"targetId": 1}) == False
        assert self.ramUpdated.unlock() == True
        assert self.ramUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramUpdated
        except RamUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramUpdated
        with self.assertRaises(RamEvent):
            raise self.ramUpdated
        with self.assertRaises(SystemStockageUpdated):
            raise self.ramUpdated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramUpdated
        with self.assertRaises(SystemStockageEvent):
            raise self.ramUpdated
        with self.assertRaises(FolderUpdated):
            raise self.ramUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramUpdated
        with self.assertRaises(FolderEvent):
            raise self.ramUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise self.ramUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.ramUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramUpdated
        with self.assertRaises(ClassEvent):
            raise self.ramUpdated
        with self.assertRaises(Event):
            raise self.ramUpdated
        with self.assertRaises(Exception):
            raise self.ramUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.ramUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamUpdated.__init_from_bytes__(received.to_bytes())
                received = RamUpdated.__init_from_json__(received.to_json())

        assert received == self.ramUpdated
        assert received.checksum == self.ramUpdated.checksum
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

        target = RamUpdated(readOnly=False)
        assert target.from_bytes(self.ramUpdated.to_bytes()) == True
        assert target == self.ramUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramUpdated.to_dict()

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
            alteredRamUpdated = RamUpdated(readOnly=False)
            assert alteredRamUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramUpdated.clone(readOnly=False)
        assert clone != self.ramUpdated

        clone._uuid = self.ramUpdated.uuid
        clone._instantiationDatetime = self.ramUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.ramUpdated.lastModificationDatetime
        assert clone == self.ramUpdated
        assert self.ramUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.ramUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramUpdated.to_dict()) == True
        assert target.checksum == self.ramUpdated.checksum
