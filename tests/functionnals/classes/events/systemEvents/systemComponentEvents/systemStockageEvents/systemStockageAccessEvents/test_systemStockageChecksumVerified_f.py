"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageChecksumVerified import *

class Test_systemStockageChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageChecksumVerified

            attribute:
                systemStockageChecksumVerified: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageChecksumVerified(self, readOnly: bool = False):
        return SystemStockageChecksumVerified(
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
            eventType="systemStockageChecksumVerified",
            event="system stockage checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageChecksumVerified",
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
            self.systemStockageChecksumVerified = self.build_systemStockageChecksumVerified()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageChecksumVerified.set_target_from_instance(source) == True
        assert self.systemStockageChecksumVerified.targetId == 55
        assert self.systemStockageChecksumVerified.targetClassUuid == source.uuid
        assert self.systemStockageChecksumVerified.targetComponentName == source.componentName
        assert self.systemStockageChecksumVerified.targetComponentType == source.componentType
        assert self.systemStockageChecksumVerified.targetSystemId == source.systemId
        assert self.systemStockageChecksumVerified.targetFolderPath == source.folderPath
        assert self.systemStockageChecksumVerified.targetFolderName == source.folderName
        assert self.systemStockageChecksumVerified.targetFolderSize == source.folderSize
        assert self.systemStockageChecksumVerified.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageChecksumVerified.treat() == True
        assert self.systemStockageChecksumVerified.processed == True
        assert self.systemStockageChecksumVerified.untreat() == True
        assert self.systemStockageChecksumVerified.processed == False

        assert self.systemStockageChecksumVerified.lock() == True
        assert self.systemStockageChecksumVerified.set_target_from_instance(source) == False
        assert self.systemStockageChecksumVerified.update({"targetId": 1}) == False
        assert self.systemStockageChecksumVerified.unlock() == True
        assert self.systemStockageChecksumVerified.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageChecksumVerified
        except SystemStockageChecksumVerified as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(FolderChecksumVerified):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(FolderAccessEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(FolderEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(ClassEvent):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(Event):
            raise self.systemStockageChecksumVerified
        with self.assertRaises(Exception):
            raise self.systemStockageChecksumVerified

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageChecksumVerified

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageChecksumVerified.__init_from_bytes__(received.to_bytes())
                received = SystemStockageChecksumVerified.__init_from_json__(received.to_json())

        assert received == self.systemStockageChecksumVerified
        assert received.checksum == self.systemStockageChecksumVerified.checksum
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

        target = SystemStockageChecksumVerified(readOnly=False)
        assert target.from_bytes(self.systemStockageChecksumVerified.to_bytes()) == True
        assert target == self.systemStockageChecksumVerified

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageChecksumVerified.to_dict()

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
            alteredSystemStockageChecksumVerified = SystemStockageChecksumVerified(readOnly=False)
            assert alteredSystemStockageChecksumVerified.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageChecksumVerified.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageChecksumVerified.clone(readOnly=False)
        assert clone != self.systemStockageChecksumVerified

        clone._uuid = self.systemStockageChecksumVerified.uuid
        clone._instantiationDatetime = self.systemStockageChecksumVerified.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageChecksumVerified.lastModificationDatetime
        assert clone == self.systemStockageChecksumVerified
        assert self.systemStockageChecksumVerified.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageChecksumVerified.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageChecksumVerified(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageChecksumVerified.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageChecksumVerified.to_dict()) == True
        assert target.checksum == self.systemStockageChecksumVerified.checksum
