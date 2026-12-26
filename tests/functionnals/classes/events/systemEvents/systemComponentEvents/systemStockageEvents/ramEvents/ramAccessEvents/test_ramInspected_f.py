"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramInspected import *

class Test_ramInspected_f(unittest.TestCase):
    """
        functional testing class of the RamInspected

            attribute:
                ramInspected: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramInspected(self, readOnly: bool = False):
        return RamInspected(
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
            eventType="ramInspected",
            event="ram inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInspected",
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
            self.ramInspected = self.build_ramInspected()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramInspected.set_target_from_instance(source) == True
        assert self.ramInspected.targetId == 55
        assert self.ramInspected.targetClassUuid == source.uuid
        assert self.ramInspected.targetComponentName == source.componentName
        assert self.ramInspected.targetComponentType == source.componentType
        assert self.ramInspected.targetSystemId == source.systemId
        assert self.ramInspected.targetFolderPath == ""
        assert self.ramInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramInspected.treat() == True
        assert self.ramInspected.processed == True
        assert self.ramInspected.untreat() == True
        assert self.ramInspected.processed == False

        assert self.ramInspected.lock() == True
        assert self.ramInspected.set_target_from_instance(source) == False
        assert self.ramInspected.update({"targetId": 1}) == False
        assert self.ramInspected.unlock() == True
        assert self.ramInspected.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramInspected
        except RamInspected as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessEvent):
            raise self.ramInspected
        with self.assertRaises(RamEvent):
            raise self.ramInspected
        with self.assertRaises(SystemStockageInspected):
            raise self.ramInspected
        with self.assertRaises(SystemStockageAccessEvent):
            raise self.ramInspected
        with self.assertRaises(SystemStockageEvent):
            raise self.ramInspected
        with self.assertRaises(FolderInspected):
            raise self.ramInspected
        with self.assertRaises(FolderAccessEvent):
            raise self.ramInspected
        with self.assertRaises(FolderEvent):
            raise self.ramInspected
        with self.assertRaises(SystemComponentInspected):
            raise self.ramInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.ramInspected
        with self.assertRaises(SystemComponentEvent):
            raise self.ramInspected
        with self.assertRaises(ClassAccessEvent):
            raise self.ramInspected
        with self.assertRaises(ClassEvent):
            raise self.ramInspected
        with self.assertRaises(Event):
            raise self.ramInspected
        with self.assertRaises(Exception):
            raise self.ramInspected

    def test_scenario_serialization_pipeline(self):
        received = self.ramInspected

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamInspected.__init_from_bytes__(received.to_bytes())
                received = RamInspected.__init_from_json__(received.to_json())

        assert received == self.ramInspected
        assert received.checksum == self.ramInspected.checksum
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

        target = RamInspected(readOnly=False)
        assert target.from_bytes(self.ramInspected.to_bytes()) == True
        assert target == self.ramInspected

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramInspected.to_dict()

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
            alteredRamInspected = RamInspected(readOnly=False)
            assert alteredRamInspected.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamInspected.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramInspected.clone(readOnly=False)
        assert clone != self.ramInspected

        clone._uuid = self.ramInspected.uuid
        clone._instantiationDatetime = self.ramInspected.instantiationDatetime
        clone._lastModificationDatetime = self.ramInspected.lastModificationDatetime
        assert clone == self.ramInspected
        assert self.ramInspected.diff(clone) == {}

        clone.targetId = 88
        assert self.ramInspected.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamInspected(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramInspected.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramInspected.to_dict()) == True
        assert target.checksum == self.ramInspected.checksum
