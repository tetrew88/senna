"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedGetSystemStockageInformations import *

class Test_failedGetSystemStockageInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetSystemStockageInformations

            attribute:
                failedGetSystemStockageInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetSystemStockageInformations(self, readOnly: bool = False):
        return FailedGetSystemStockageInformations(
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
            eventType="failedGetSystemStockageInformations",
            event="failed get system stockage informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemStockageInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemStockageInformations",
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
            self.failedGetSystemStockageInformations = self.build_failedGetSystemStockageInformations()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetSystemStockageInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemStockageInformations.targetId == 55
        assert self.failedGetSystemStockageInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemStockageInformations.targetComponentName == source.componentName
        assert self.failedGetSystemStockageInformations.targetComponentType == source.componentType
        assert self.failedGetSystemStockageInformations.targetSystemId == source.systemId
        assert self.failedGetSystemStockageInformations.targetFolderPath == source.folderPath
        assert self.failedGetSystemStockageInformations.targetFolderName == source.folderName
        assert self.failedGetSystemStockageInformations.targetFolderSize == source.folderSize
        assert self.failedGetSystemStockageInformations.targetFolderFileCount == source.folderFileCount
        assert self.failedGetSystemStockageInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetSystemStockageInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetSystemStockageInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedGetSystemStockageInformations.treat() == True
        assert self.failedGetSystemStockageInformations.processed == True
        assert self.failedGetSystemStockageInformations.untreat() == True
        assert self.failedGetSystemStockageInformations.processed == False

        assert self.failedGetSystemStockageInformations.lock() == True
        assert self.failedGetSystemStockageInformations.set_target_from_instance(source) == False
        assert self.failedGetSystemStockageInformations.update({"targetId": 1}) == False
        assert self.failedGetSystemStockageInformations.unlock() == True
        assert self.failedGetSystemStockageInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetSystemStockageInformations
        except FailedGetSystemStockageInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageAccessError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(SystemStockageError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(SystemStockageEvent):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(FolderAccessError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(FolderError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(FolderEvent):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(SystemComponentError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(SystemComponentEvent):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(ClassError):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(Error):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(Event):
            raise self.failedGetSystemStockageInformations
        with self.assertRaises(Exception):
            raise self.failedGetSystemStockageInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetSystemStockageInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetSystemStockageInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetSystemStockageInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetSystemStockageInformations
        assert received.checksum == self.failedGetSystemStockageInformations.checksum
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

        target = FailedGetSystemStockageInformations(readOnly=False)
        assert target.from_bytes(self.failedGetSystemStockageInformations.to_bytes()) == True
        assert target == self.failedGetSystemStockageInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetSystemStockageInformations.to_dict()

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
            alteredFailedGetSystemStockageInformations = FailedGetSystemStockageInformations(readOnly=False)
            assert alteredFailedGetSystemStockageInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetSystemStockageInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetSystemStockageInformations.clone(readOnly=False)
        assert clone != self.failedGetSystemStockageInformations

        clone._uuid = self.failedGetSystemStockageInformations.uuid
        clone._instantiationDatetime = self.failedGetSystemStockageInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetSystemStockageInformations.lastModificationDatetime
        assert clone == self.failedGetSystemStockageInformations
        assert self.failedGetSystemStockageInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetSystemStockageInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetSystemStockageInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetSystemStockageInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetSystemStockageInformations.to_dict()) == True
        assert target.checksum == self.failedGetSystemStockageInformations.checksum
