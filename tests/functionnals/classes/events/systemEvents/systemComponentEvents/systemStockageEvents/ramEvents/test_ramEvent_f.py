"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramEvent import *
from classes.systems.systemComponents.systemStockages.mainRam import *

class Test_ramEvent_f(unittest.TestCase):
    """
        functional testing class of the RamEvent

            attribute:
                ramEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_ramEvent(self, readOnly: bool = False):
        return RamEvent(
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
            eventType="ramEvent",
            event="ram event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamEvent",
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
            self.ramEvent = self.build_ramEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramEvent.set_target_from_instance(source) == True
        assert self.ramEvent.targetId == 55
        assert self.ramEvent.targetClassUuid == source.uuid
        assert self.ramEvent.targetComponentName == source.componentName
        assert self.ramEvent.targetComponentType == source.componentType
        assert self.ramEvent.targetSystemId == source.systemId
        assert self.ramEvent.targetFolderPath == ""
        assert self.ramEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramEvent.treat() == True
        assert self.ramEvent.processed == True
        assert self.ramEvent.untreat() == True
        assert self.ramEvent.processed == False

        assert self.ramEvent.lock() == True
        assert self.ramEvent.set_target_from_instance(source) == False
        assert self.ramEvent.update({"targetId": 1}) == False
        assert self.ramEvent.unlock() == True
        assert self.ramEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramEvent
        except RamEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.ramEvent
        with self.assertRaises(FolderEvent):
            raise self.ramEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.ramEvent
        with self.assertRaises(ClassEvent):
            raise self.ramEvent
        with self.assertRaises(Event):
            raise self.ramEvent
        with self.assertRaises(Exception):
            raise self.ramEvent

    def test_scenario_serialization_pipeline(self):
        received = self.ramEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamEvent.__init_from_bytes__(received.to_bytes())
                received = RamEvent.__init_from_json__(received.to_json())

        assert received == self.ramEvent
        assert received.checksum == self.ramEvent.checksum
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

        target = RamEvent(readOnly=False)
        assert target.from_bytes(self.ramEvent.to_bytes()) == True
        assert target == self.ramEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramEvent.to_dict()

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
            alteredRamEvent = RamEvent(readOnly=False)
            assert alteredRamEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramEvent.clone(readOnly=False)
        assert clone != self.ramEvent

        clone._uuid = self.ramEvent.uuid
        clone._instantiationDatetime = self.ramEvent.instantiationDatetime
        clone._lastModificationDatetime = self.ramEvent.lastModificationDatetime
        assert clone == self.ramEvent
        assert self.ramEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.ramEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramEvent.to_dict()) == True
        assert target.checksum == self.ramEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainRam(id=70)
        assert self.ramEvent.set_target_from_instance(mainInstance) == True
        assert self.ramEvent.targetId == 70
        assert self.ramEvent.targetClassName == "MainRam"
        assert self.ramEvent.isConform == True
