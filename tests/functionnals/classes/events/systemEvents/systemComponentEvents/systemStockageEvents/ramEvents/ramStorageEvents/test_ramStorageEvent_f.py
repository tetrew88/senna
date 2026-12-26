"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramStorageEvent import *

class Test_ramStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the RamStorageEvent

            attribute:
                ramStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramStorageEvent(self, readOnly: bool = False):
        return RamStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="ramStorageEvent",
            event="ram storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStorageEvent",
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
            self.ramStorageEvent = self.build_ramStorageEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramStorageEvent.set_target_from_instance(source) == True
        assert self.ramStorageEvent.targetId == 55
        assert self.ramStorageEvent.targetClassUuid == source.uuid
        assert self.ramStorageEvent.targetComponentName == source.componentName
        assert self.ramStorageEvent.targetComponentType == source.componentType
        assert self.ramStorageEvent.targetSystemId == source.systemId
        assert self.ramStorageEvent.targetFolderPath == ""
        assert self.ramStorageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramStorageEvent.treat() == True
        assert self.ramStorageEvent.processed == True
        assert self.ramStorageEvent.untreat() == True
        assert self.ramStorageEvent.processed == False

        assert self.ramStorageEvent.lock() == True
        assert self.ramStorageEvent.set_target_from_instance(source) == False
        assert self.ramStorageEvent.update({"targetId": 1}) == False
        assert self.ramStorageEvent.unlock() == True
        assert self.ramStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramStorageEvent
        except RamStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamEvent):
            raise self.ramStorageEvent
        with self.assertRaises(SystemStockageStorageEvent):
            raise self.ramStorageEvent
        with self.assertRaises(SystemStockageEvent):
            raise self.ramStorageEvent
        with self.assertRaises(FolderStorageEvent):
            raise self.ramStorageEvent
        with self.assertRaises(FolderEvent):
            raise self.ramStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.ramStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.ramStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.ramStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.ramStorageEvent
        with self.assertRaises(Event):
            raise self.ramStorageEvent
        with self.assertRaises(Exception):
            raise self.ramStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.ramStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamStorageEvent.__init_from_bytes__(received.to_bytes())
                received = RamStorageEvent.__init_from_json__(received.to_json())

        assert received == self.ramStorageEvent
        assert received.checksum == self.ramStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = RamStorageEvent(readOnly=False)
        assert target.from_bytes(self.ramStorageEvent.to_bytes()) == True
        assert target == self.ramStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredRamStorageEvent = RamStorageEvent(readOnly=False)
            assert alteredRamStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramStorageEvent.clone(readOnly=False)
        assert clone != self.ramStorageEvent

        clone._uuid = self.ramStorageEvent.uuid
        clone._instantiationDatetime = self.ramStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.ramStorageEvent.lastModificationDatetime
        assert clone == self.ramStorageEvent
        assert self.ramStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.ramStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramStorageEvent.to_dict()) == True
        assert target.checksum == self.ramStorageEvent.checksum
