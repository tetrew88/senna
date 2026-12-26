"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedGetRamInformations import *

class Test_failedGetRamInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetRamInformations

            attribute:
                failedGetRamInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetRamInformations(self, readOnly: bool = False):
        return FailedGetRamInformations(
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
            eventType="failedGetRamInformations",
            event="failed get ram informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetRamInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetRamInformations",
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
            self.failedGetRamInformations = self.build_failedGetRamInformations()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetRamInformations.set_target_from_instance(source) == True
        assert self.failedGetRamInformations.targetId == 55
        assert self.failedGetRamInformations.targetClassUuid == source.uuid
        assert self.failedGetRamInformations.targetComponentName == source.componentName
        assert self.failedGetRamInformations.targetComponentType == source.componentType
        assert self.failedGetRamInformations.targetSystemId == source.systemId
        assert self.failedGetRamInformations.targetFolderPath == ""
        assert self.failedGetRamInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetRamInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetRamInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedGetRamInformations.treat() == True
        assert self.failedGetRamInformations.processed == True
        assert self.failedGetRamInformations.untreat() == True
        assert self.failedGetRamInformations.processed == False

        assert self.failedGetRamInformations.lock() == True
        assert self.failedGetRamInformations.set_target_from_instance(source) == False
        assert self.failedGetRamInformations.update({"targetId": 1}) == False
        assert self.failedGetRamInformations.unlock() == True
        assert self.failedGetRamInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetRamInformations
        except FailedGetRamInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessError):
            raise self.failedGetRamInformations
        with self.assertRaises(RamError):
            raise self.failedGetRamInformations
        with self.assertRaises(RamEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(FailedGetSystemStockageInformations):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemStockageAccessError):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemStockageError):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemStockageEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(FolderAccessError):
            raise self.failedGetRamInformations
        with self.assertRaises(FolderError):
            raise self.failedGetRamInformations
        with self.assertRaises(FolderEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemComponentError):
            raise self.failedGetRamInformations
        with self.assertRaises(SystemComponentEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetRamInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(ClassError):
            raise self.failedGetRamInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetRamInformations
        with self.assertRaises(Error):
            raise self.failedGetRamInformations
        with self.assertRaises(Event):
            raise self.failedGetRamInformations
        with self.assertRaises(Exception):
            raise self.failedGetRamInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetRamInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetRamInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetRamInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetRamInformations
        assert received.checksum == self.failedGetRamInformations.checksum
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

        target = FailedGetRamInformations(readOnly=False)
        assert target.from_bytes(self.failedGetRamInformations.to_bytes()) == True
        assert target == self.failedGetRamInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetRamInformations.to_dict()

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
            alteredFailedGetRamInformations = FailedGetRamInformations(readOnly=False)
            assert alteredFailedGetRamInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetRamInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetRamInformations.clone(readOnly=False)
        assert clone != self.failedGetRamInformations

        clone._uuid = self.failedGetRamInformations.uuid
        clone._instantiationDatetime = self.failedGetRamInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetRamInformations.lastModificationDatetime
        assert clone == self.failedGetRamInformations
        assert self.failedGetRamInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetRamInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetRamInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetRamInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetRamInformations.to_dict()) == True
        assert target.checksum == self.failedGetRamInformations.checksum
