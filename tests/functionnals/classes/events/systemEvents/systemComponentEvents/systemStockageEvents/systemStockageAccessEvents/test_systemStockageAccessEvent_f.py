"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageAccessEvent import *

class Test_systemStockageAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageAccessEvent

            attribute:
                systemStockageAccessEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageAccessEvent(self, readOnly: bool = False):
        return SystemStockageAccessEvent(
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
            eventType="systemStockageAccessEvent",
            event="system stockage access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAccessEvent",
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
            self.systemStockageAccessEvent = self.build_systemStockageAccessEvent()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageAccessEvent.set_target_from_instance(source) == True
        assert self.systemStockageAccessEvent.targetId == 55
        assert self.systemStockageAccessEvent.targetClassUuid == source.uuid
        assert self.systemStockageAccessEvent.targetComponentName == source.componentName
        assert self.systemStockageAccessEvent.targetComponentType == source.componentType
        assert self.systemStockageAccessEvent.targetSystemId == source.systemId
        assert self.systemStockageAccessEvent.targetFolderPath == source.folderPath
        assert self.systemStockageAccessEvent.targetFolderName == source.folderName
        assert self.systemStockageAccessEvent.targetFolderSize == source.folderSize
        assert self.systemStockageAccessEvent.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageAccessEvent.treat() == True
        assert self.systemStockageAccessEvent.processed == True
        assert self.systemStockageAccessEvent.untreat() == True
        assert self.systemStockageAccessEvent.processed == False

        assert self.systemStockageAccessEvent.lock() == True
        assert self.systemStockageAccessEvent.set_target_from_instance(source) == False
        assert self.systemStockageAccessEvent.update({"targetId": 1}) == False
        assert self.systemStockageAccessEvent.unlock() == True
        assert self.systemStockageAccessEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageAccessEvent
        except SystemStockageAccessEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(FolderAccessEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(FolderEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStockageAccessEvent
        with self.assertRaises(Event):
            raise self.systemStockageAccessEvent
        with self.assertRaises(Exception):
            raise self.systemStockageAccessEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageAccessEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageAccessEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStockageAccessEvent.__init_from_json__(received.to_json())

        assert received == self.systemStockageAccessEvent
        assert received.checksum == self.systemStockageAccessEvent.checksum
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

        target = SystemStockageAccessEvent(readOnly=False)
        assert target.from_bytes(self.systemStockageAccessEvent.to_bytes()) == True
        assert target == self.systemStockageAccessEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageAccessEvent.to_dict()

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
            alteredSystemStockageAccessEvent = SystemStockageAccessEvent(readOnly=False)
            assert alteredSystemStockageAccessEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageAccessEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageAccessEvent.clone(readOnly=False)
        assert clone != self.systemStockageAccessEvent

        clone._uuid = self.systemStockageAccessEvent.uuid
        clone._instantiationDatetime = self.systemStockageAccessEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageAccessEvent.lastModificationDatetime
        assert clone == self.systemStockageAccessEvent
        assert self.systemStockageAccessEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageAccessEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageAccessEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageAccessEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageAccessEvent.to_dict()) == True
        assert target.checksum == self.systemStockageAccessEvent.checksum
