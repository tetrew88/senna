"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageEvent import *
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *

class Test_systemStockageEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageEvent

            attribute:
                systemStockageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_systemStockageEvent(self, readOnly: bool = False):
        return SystemStockageEvent(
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
            eventType="systemStockageEvent",
            event="system stockage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageEvent",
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
            self.systemStockageEvent = self.build_systemStockageEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageEvent.set_target_from_instance(source) == True
        assert self.systemStockageEvent.targetId == 55
        assert self.systemStockageEvent.targetClassUuid == source.uuid
        assert self.systemStockageEvent.targetComponentName == source.componentName
        assert self.systemStockageEvent.targetComponentType == source.componentType
        assert self.systemStockageEvent.targetSystemId == source.systemId
        assert self.systemStockageEvent.targetFolderPath == source.folderPath
        assert self.systemStockageEvent.targetFolderName == source.folderName
        assert self.systemStockageEvent.targetFolderSize == source.folderSize
        assert self.systemStockageEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageEvent.treat() == True
        assert self.systemStockageEvent.processed == True
        assert self.systemStockageEvent.untreat() == True
        assert self.systemStockageEvent.processed == False

        assert self.systemStockageEvent.lock() == True
        assert self.systemStockageEvent.set_target_from_instance(source) == False
        assert self.systemStockageEvent.update({"targetId": 1}) == False
        assert self.systemStockageEvent.unlock() == True
        assert self.systemStockageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageEvent
        except SystemStockageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(FolderEvent):
            raise self.systemStockageEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageEvent
        with self.assertRaises(Event):
            raise self.systemStockageEvent
        with self.assertRaises(Exception):
            raise self.systemStockageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageEvent
        assert received.checksum == self.systemStockageEvent.checksum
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

        target = SystemStockageEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageEvent.to_bytes()) == True
        assert target == self.systemStockageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageEvent.to_dict()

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
            alteredSystemStockageEvent = SystemStockageEvent(readOnly=False)
            assert alteredSystemStockageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageEvent.clone(readOnly=False)
        assert clone != self.systemStockageEvent

        clone._uuid = self.systemStockageEvent.uuid
        clone._instantiationDatetime = self.systemStockageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageEvent.lastModificationDatetime
        assert clone == self.systemStockageEvent
        assert self.systemStockageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageEvent.to_dict()) == True
        assert target.checksum == self.systemStockageEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystemStockage(id=70)
        assert self.systemStockageEvent.set_target_from_instance(mainInstance) == True
        assert self.systemStockageEvent.targetId == 70
        assert self.systemStockageEvent.targetClassName == "MainSystemStockage"
        assert self.systemStockageEvent.isConform == True
