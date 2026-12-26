"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramChecksumVerified import *

class Test_ramChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the RamChecksumVerified

            attribute:
                ramChecksumVerified: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramChecksumVerified(self, readOnly: bool = False):
        return RamChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="ramChecksumVerified",
            event="ram checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamChecksumVerified",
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
            self.ramChecksumVerified = self.build_ramChecksumVerified()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramChecksumVerified.set_target_from_instance(source) == True
        assert self.ramChecksumVerified.targetId == 55
        assert self.ramChecksumVerified.targetClassUuid == source.uuid
        assert self.ramChecksumVerified.targetComponentName == source.componentName
        assert self.ramChecksumVerified.targetComponentType == source.componentType
        assert self.ramChecksumVerified.targetSystemId == source.systemId
        assert self.ramChecksumVerified.targetFolderPath == ""
        assert self.ramChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramChecksumVerified.treat() == True
        assert self.ramChecksumVerified.processed == True
        assert self.ramChecksumVerified.untreat() == True
        assert self.ramChecksumVerified.processed == False

        assert self.ramChecksumVerified.lock() == True
        assert self.ramChecksumVerified.set_target_from_instance(source) == False
        assert self.ramChecksumVerified.update({"targetId": 1}) == False
        assert self.ramChecksumVerified.unlock() == True
        assert self.ramChecksumVerified.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramChecksumVerified
        except RamChecksumVerified as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(RamEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemStockageChecksumVerified):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemStockageAccessEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemStockageEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(FolderChecksumVerified):
            raise self.ramChecksumVerified
        with self.assertRaises(FolderAccessEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(FolderEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(ClassEvent):
            raise self.ramChecksumVerified
        with self.assertRaises(Event):
            raise self.ramChecksumVerified
        with self.assertRaises(Exception):
            raise self.ramChecksumVerified

    def test_scenario_serialization_pipeline(self):
        received = self.ramChecksumVerified

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamChecksumVerified.__init_from_bytes__(received.to_bytes())
                received = RamChecksumVerified.__init_from_json__(received.to_json())

        assert received == self.ramChecksumVerified
        assert received.checksum == self.ramChecksumVerified.checksum
        assert received.isValid == False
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

        target = RamChecksumVerified(readOnly=False)
        assert target.from_bytes(self.ramChecksumVerified.to_bytes()) == True
        assert target == self.ramChecksumVerified

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramChecksumVerified.to_dict()

        for key, alteredValue in [
            ("isValid", True),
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
            alteredRamChecksumVerified = RamChecksumVerified(readOnly=False)
            assert alteredRamChecksumVerified.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamChecksumVerified.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramChecksumVerified.clone(readOnly=False)
        assert clone != self.ramChecksumVerified

        clone._uuid = self.ramChecksumVerified.uuid
        clone._instantiationDatetime = self.ramChecksumVerified.instantiationDatetime
        clone._lastModificationDatetime = self.ramChecksumVerified.lastModificationDatetime
        assert clone == self.ramChecksumVerified
        assert self.ramChecksumVerified.diff(clone) == {}

        clone.targetId = 88
        assert self.ramChecksumVerified.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamChecksumVerified(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramChecksumVerified.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramChecksumVerified.to_dict()) == True
        assert target.checksum == self.ramChecksumVerified.checksum
