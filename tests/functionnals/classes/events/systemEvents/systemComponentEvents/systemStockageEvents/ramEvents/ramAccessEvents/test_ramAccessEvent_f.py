"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramAccessEvent import *

class Test_ramAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the RamAccessEvent

            attribute:
                ramAccessEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramAccessEvent(self, readOnly: bool = False):
        return RamAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="ramAccessEvent",
            event="ram access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessEvent",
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
            self.ramAccessEvent = self.build_ramAccessEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramAccessEvent.set_target_from_instance(source) == True
        assert self.ramAccessEvent.targetId == 55
        assert self.ramAccessEvent.targetClassUuid == source.uuid
        assert self.ramAccessEvent.targetComponentName == source.componentName
        assert self.ramAccessEvent.targetComponentType == source.componentType
        assert self.ramAccessEvent.targetSystemId == source.systemId
        assert self.ramAccessEvent.targetFolderPath == ""
        assert self.ramAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramAccessEvent.treat() == True
        assert self.ramAccessEvent.processed == True
        assert self.ramAccessEvent.untreat() == True
        assert self.ramAccessEvent.processed == False

        assert self.ramAccessEvent.lock() == True
        assert self.ramAccessEvent.set_target_from_instance(source) == False
        assert self.ramAccessEvent.update({"targetId": 1}) == False
        assert self.ramAccessEvent.unlock() == True
        assert self.ramAccessEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramAccessEvent
        except RamAccessEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamEvent):
            raise self.ramAccessEvent
        with self.assertRaises(SystemStockageAccessEvent):
            raise self.ramAccessEvent
        with self.assertRaises(SystemStockageEvent):
            raise self.ramAccessEvent
        with self.assertRaises(FolderAccessEvent):
            raise self.ramAccessEvent
        with self.assertRaises(FolderEvent):
            raise self.ramAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.ramAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.ramAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise self.ramAccessEvent
        with self.assertRaises(ClassEvent):
            raise self.ramAccessEvent
        with self.assertRaises(Event):
            raise self.ramAccessEvent
        with self.assertRaises(Exception):
            raise self.ramAccessEvent

    def test_scenario_serialization_pipeline(self):
        received = self.ramAccessEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamAccessEvent.__init_from_bytes__(received.to_bytes())
                received = RamAccessEvent.__init_from_json__(received.to_json())

        assert received == self.ramAccessEvent
        assert received.checksum == self.ramAccessEvent.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = RamAccessEvent(readOnly=False)
        assert target.from_bytes(self.ramAccessEvent.to_bytes()) == True
        assert target == self.ramAccessEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramAccessEvent.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredRamAccessEvent = RamAccessEvent(readOnly=False)
            assert alteredRamAccessEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamAccessEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramAccessEvent.clone(readOnly=False)
        assert clone != self.ramAccessEvent

        clone._uuid = self.ramAccessEvent.uuid
        clone._instantiationDatetime = self.ramAccessEvent.instantiationDatetime
        clone._lastModificationDatetime = self.ramAccessEvent.lastModificationDatetime
        assert clone == self.ramAccessEvent
        assert self.ramAccessEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.ramAccessEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamAccessEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramAccessEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramAccessEvent.to_dict()) == True
        assert target.checksum == self.ramAccessEvent.checksum
