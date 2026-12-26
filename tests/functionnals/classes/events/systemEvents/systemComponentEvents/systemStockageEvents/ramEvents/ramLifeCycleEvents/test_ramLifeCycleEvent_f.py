"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramLifeCycleEvent import *

class Test_ramLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the RamLifeCycleEvent

            attribute:
                ramLifeCycleEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramLifeCycleEvent(self, readOnly: bool = False):
        return RamLifeCycleEvent(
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
            eventType="ramLifeCycleEvent",
            event="ram life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLifeCycleEvent",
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
            self.ramLifeCycleEvent = self.build_ramLifeCycleEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramLifeCycleEvent.set_target_from_instance(source) == True
        assert self.ramLifeCycleEvent.targetId == 55
        assert self.ramLifeCycleEvent.targetClassUuid == source.uuid
        assert self.ramLifeCycleEvent.targetComponentName == source.componentName
        assert self.ramLifeCycleEvent.targetComponentType == source.componentType
        assert self.ramLifeCycleEvent.targetSystemId == source.systemId
        assert self.ramLifeCycleEvent.targetFolderPath == ""
        assert self.ramLifeCycleEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLifeCycleEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLifeCycleEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramLifeCycleEvent.treat() == True
        assert self.ramLifeCycleEvent.processed == True
        assert self.ramLifeCycleEvent.untreat() == True
        assert self.ramLifeCycleEvent.processed == False

        assert self.ramLifeCycleEvent.lock() == True
        assert self.ramLifeCycleEvent.set_target_from_instance(source) == False
        assert self.ramLifeCycleEvent.update({"targetId": 1}) == False
        assert self.ramLifeCycleEvent.unlock() == True
        assert self.ramLifeCycleEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramLifeCycleEvent
        except RamLifeCycleEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(SystemStockageEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(FolderEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise self.ramLifeCycleEvent
        with self.assertRaises(Event):
            raise self.ramLifeCycleEvent
        with self.assertRaises(Exception):
            raise self.ramLifeCycleEvent

    def test_scenario_serialization_pipeline(self):
        received = self.ramLifeCycleEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamLifeCycleEvent.__init_from_bytes__(received.to_bytes())
                received = RamLifeCycleEvent.__init_from_json__(received.to_json())

        assert received == self.ramLifeCycleEvent
        assert received.checksum == self.ramLifeCycleEvent.checksum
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

        target = RamLifeCycleEvent(readOnly=False)
        assert target.from_bytes(self.ramLifeCycleEvent.to_bytes()) == True
        assert target == self.ramLifeCycleEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramLifeCycleEvent.to_dict()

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
            alteredRamLifeCycleEvent = RamLifeCycleEvent(readOnly=False)
            assert alteredRamLifeCycleEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamLifeCycleEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramLifeCycleEvent.clone(readOnly=False)
        assert clone != self.ramLifeCycleEvent

        clone._uuid = self.ramLifeCycleEvent.uuid
        clone._instantiationDatetime = self.ramLifeCycleEvent.instantiationDatetime
        clone._lastModificationDatetime = self.ramLifeCycleEvent.lastModificationDatetime
        assert clone == self.ramLifeCycleEvent
        assert self.ramLifeCycleEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.ramLifeCycleEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamLifeCycleEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramLifeCycleEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramLifeCycleEvent.to_dict()) == True
        assert target.checksum == self.ramLifeCycleEvent.checksum
