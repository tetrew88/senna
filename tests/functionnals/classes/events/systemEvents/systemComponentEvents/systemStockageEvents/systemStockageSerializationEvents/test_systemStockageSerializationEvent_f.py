"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerializationEvent import *

class Test_systemStockageSerializationEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageSerializationEvent

            attribute:
                systemStockageSerializationEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageSerializationEvent(self, readOnly: bool = False):
        return SystemStockageSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="systemStockageSerializationEvent",
            event="system stockage serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSerializationEvent",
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
            self.systemStockageSerializationEvent = self.build_systemStockageSerializationEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageSerializationEvent.set_target_from_instance(source) == True
        assert self.systemStockageSerializationEvent.targetId == 55
        assert self.systemStockageSerializationEvent.targetClassUuid == source.uuid
        assert self.systemStockageSerializationEvent.targetComponentName == source.componentName
        assert self.systemStockageSerializationEvent.targetComponentType == source.componentType
        assert self.systemStockageSerializationEvent.targetSystemId == source.systemId
        assert self.systemStockageSerializationEvent.targetFolderPath == source.folderPath
        assert self.systemStockageSerializationEvent.targetFolderName == source.folderName
        assert self.systemStockageSerializationEvent.targetFolderSize == source.folderSize
        assert self.systemStockageSerializationEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageSerializationEvent.treat() == True
        assert self.systemStockageSerializationEvent.processed == True
        assert self.systemStockageSerializationEvent.untreat() == True
        assert self.systemStockageSerializationEvent.processed == False

        assert self.systemStockageSerializationEvent.lock() == True
        assert self.systemStockageSerializationEvent.set_target_from_instance(source) == False
        assert self.systemStockageSerializationEvent.update({"targetId": 1}) == False
        assert self.systemStockageSerializationEvent.unlock() == True
        assert self.systemStockageSerializationEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageSerializationEvent
        except SystemStockageSerializationEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(FolderSerializationEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(Event):
            raise self.systemStockageSerializationEvent
        with self.assertRaises(Exception):
            raise self.systemStockageSerializationEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageSerializationEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageSerializationEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageSerializationEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageSerializationEvent
        assert received.checksum == self.systemStockageSerializationEvent.checksum
        assert received.serializationFormat == "json"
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

        target = SystemStockageSerializationEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageSerializationEvent.to_bytes()) == True
        assert target == self.systemStockageSerializationEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageSerializationEvent.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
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
            alteredSystemStockageSerializationEvent = SystemStockageSerializationEvent(readOnly=False)
            assert alteredSystemStockageSerializationEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageSerializationEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageSerializationEvent.clone(readOnly=False)
        assert clone != self.systemStockageSerializationEvent

        clone._uuid = self.systemStockageSerializationEvent.uuid
        clone._instantiationDatetime = self.systemStockageSerializationEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageSerializationEvent.lastModificationDatetime
        assert clone == self.systemStockageSerializationEvent
        assert self.systemStockageSerializationEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageSerializationEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageSerializationEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageSerializationEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageSerializationEvent.to_dict()) == True
        assert target.checksum == self.systemStockageSerializationEvent.checksum
