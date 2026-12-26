"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateEvent import *

class Test_systemStockageStateEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageStateEvent

            attribute:
                systemStockageStateEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageStateEvent(self, readOnly: bool = False):
        return SystemStockageStateEvent(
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
            eventType="systemStockageStateEvent",
            event="system stockage state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageStateEvent",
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
            self.systemStockageStateEvent = self.build_systemStockageStateEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageStateEvent.set_target_from_instance(source) == True
        assert self.systemStockageStateEvent.targetId == 55
        assert self.systemStockageStateEvent.targetClassUuid == source.uuid
        assert self.systemStockageStateEvent.targetComponentName == source.componentName
        assert self.systemStockageStateEvent.targetComponentType == source.componentType
        assert self.systemStockageStateEvent.targetSystemId == source.systemId
        assert self.systemStockageStateEvent.targetFolderPath == source.folderPath
        assert self.systemStockageStateEvent.targetFolderName == source.folderName
        assert self.systemStockageStateEvent.targetFolderSize == source.folderSize
        assert self.systemStockageStateEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageStateEvent.treat() == True
        assert self.systemStockageStateEvent.processed == True
        assert self.systemStockageStateEvent.untreat() == True
        assert self.systemStockageStateEvent.processed == False

        assert self.systemStockageStateEvent.lock() == True
        assert self.systemStockageStateEvent.set_target_from_instance(source) == False
        assert self.systemStockageStateEvent.update({"targetId": 1}) == False
        assert self.systemStockageStateEvent.unlock() == True
        assert self.systemStockageStateEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageStateEvent
        except SystemStockageStateEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(FolderStateEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageStateEvent
        with self.assertRaises(Event):
            raise self.systemStockageStateEvent
        with self.assertRaises(Exception):
            raise self.systemStockageStateEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageStateEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageStateEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageStateEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageStateEvent
        assert received.checksum == self.systemStockageStateEvent.checksum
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

        target = SystemStockageStateEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageStateEvent.to_bytes()) == True
        assert target == self.systemStockageStateEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageStateEvent.to_dict()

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
            alteredSystemStockageStateEvent = SystemStockageStateEvent(readOnly=False)
            assert alteredSystemStockageStateEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageStateEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageStateEvent.clone(readOnly=False)
        assert clone != self.systemStockageStateEvent

        clone._uuid = self.systemStockageStateEvent.uuid
        clone._instantiationDatetime = self.systemStockageStateEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageStateEvent.lastModificationDatetime
        assert clone == self.systemStockageStateEvent
        assert self.systemStockageStateEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageStateEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageStateEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageStateEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageStateEvent.to_dict()) == True
        assert target.checksum == self.systemStockageStateEvent.checksum
