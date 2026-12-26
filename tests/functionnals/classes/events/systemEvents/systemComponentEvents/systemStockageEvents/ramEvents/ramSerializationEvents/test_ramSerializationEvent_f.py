"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerializationEvent import *

class Test_ramSerializationEvent_f(unittest.TestCase):
    """
        functional testing class of the RamSerializationEvent

            attribute:
                ramSerializationEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramSerializationEvent(self, readOnly: bool = False):
        return RamSerializationEvent(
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
            eventType="ramSerializationEvent",
            event="ram serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerializationEvent",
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
            self.ramSerializationEvent = self.build_ramSerializationEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramSerializationEvent.set_target_from_instance(source) == True
        assert self.ramSerializationEvent.targetId == 55
        assert self.ramSerializationEvent.targetClassUuid == source.uuid
        assert self.ramSerializationEvent.targetComponentName == source.componentName
        assert self.ramSerializationEvent.targetComponentType == source.componentType
        assert self.ramSerializationEvent.targetSystemId == source.systemId
        assert self.ramSerializationEvent.targetFolderPath == ""
        assert self.ramSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramSerializationEvent.treat() == True
        assert self.ramSerializationEvent.processed == True
        assert self.ramSerializationEvent.untreat() == True
        assert self.ramSerializationEvent.processed == False

        assert self.ramSerializationEvent.lock() == True
        assert self.ramSerializationEvent.set_target_from_instance(source) == False
        assert self.ramSerializationEvent.update({"targetId": 1}) == False
        assert self.ramSerializationEvent.unlock() == True
        assert self.ramSerializationEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramSerializationEvent
        except RamSerializationEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(SystemStockageSerializationEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(SystemStockageEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(FolderSerializationEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(FolderEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(ClassEvent):
            raise self.ramSerializationEvent
        with self.assertRaises(Event):
            raise self.ramSerializationEvent
        with self.assertRaises(Exception):
            raise self.ramSerializationEvent

    def test_scenario_serialization_pipeline(self):
        received = self.ramSerializationEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamSerializationEvent.__init_from_bytes__(received.to_bytes())
                received = RamSerializationEvent.__init_from_json__(received.to_json())

        assert received == self.ramSerializationEvent
        assert received.checksum == self.ramSerializationEvent.checksum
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

        target = RamSerializationEvent(readOnly=False)
        assert target.from_bytes(self.ramSerializationEvent.to_bytes()) == True
        assert target == self.ramSerializationEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramSerializationEvent.to_dict()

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
            alteredRamSerializationEvent = RamSerializationEvent(readOnly=False)
            assert alteredRamSerializationEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamSerializationEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramSerializationEvent.clone(readOnly=False)
        assert clone != self.ramSerializationEvent

        clone._uuid = self.ramSerializationEvent.uuid
        clone._instantiationDatetime = self.ramSerializationEvent.instantiationDatetime
        clone._lastModificationDatetime = self.ramSerializationEvent.lastModificationDatetime
        assert clone == self.ramSerializationEvent
        assert self.ramSerializationEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.ramSerializationEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamSerializationEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramSerializationEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramSerializationEvent.to_dict()) == True
        assert target.checksum == self.ramSerializationEvent.checksum
