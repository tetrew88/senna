"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessError import *

class Test_ramAccessError_f(unittest.TestCase):
    """
        functional testing class of the RamAccessError

            attribute:
                ramAccessError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramAccessError(self, readOnly: bool = False):
        return RamAccessError(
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
            eventType="ramAccessError",
            event="ram access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessError",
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
            self.ramAccessError = self.build_ramAccessError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramAccessError.set_target_from_instance(source) == True
        assert self.ramAccessError.targetId == 55
        assert self.ramAccessError.targetClassUuid == source.uuid
        assert self.ramAccessError.targetComponentName == source.componentName
        assert self.ramAccessError.targetComponentType == source.componentType
        assert self.ramAccessError.targetSystemId == source.systemId
        assert self.ramAccessError.targetFolderPath == ""
        assert self.ramAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramAccessError.treat() == True
        assert self.ramAccessError.processed == True
        assert self.ramAccessError.untreat() == True
        assert self.ramAccessError.processed == False

        assert self.ramAccessError.lock() == True
        assert self.ramAccessError.set_target_from_instance(source) == False
        assert self.ramAccessError.update({"targetId": 1}) == False
        assert self.ramAccessError.unlock() == True
        assert self.ramAccessError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramAccessError
        except RamAccessError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramAccessError
        with self.assertRaises(RamEvent):
            raise self.ramAccessError
        with self.assertRaises(SystemStockageAccessError):
            raise self.ramAccessError
        with self.assertRaises(SystemStockageError):
            raise self.ramAccessError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramAccessError
        with self.assertRaises(FolderAccessError):
            raise self.ramAccessError
        with self.assertRaises(FolderError):
            raise self.ramAccessError
        with self.assertRaises(FolderEvent):
            raise self.ramAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise self.ramAccessError
        with self.assertRaises(SystemComponentError):
            raise self.ramAccessError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramAccessError
        with self.assertRaises(ClassAccessError):
            raise self.ramAccessError
        with self.assertRaises(ClassAccessEvent):
            raise self.ramAccessError
        with self.assertRaises(ClassError):
            raise self.ramAccessError
        with self.assertRaises(ClassEvent):
            raise self.ramAccessError
        with self.assertRaises(Error):
            raise self.ramAccessError
        with self.assertRaises(Event):
            raise self.ramAccessError
        with self.assertRaises(Exception):
            raise self.ramAccessError

    def test_scenario_serialization_pipeline(self):
        received = self.ramAccessError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamAccessError.__init_from_bytes__(received.to_bytes())
                received = RamAccessError.__init_from_json__(received.to_json())

        assert received == self.ramAccessError
        assert received.checksum == self.ramAccessError.checksum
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

        target = RamAccessError(readOnly=False)
        assert target.from_bytes(self.ramAccessError.to_bytes()) == True
        assert target == self.ramAccessError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramAccessError.to_dict()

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
            alteredRamAccessError = RamAccessError(readOnly=False)
            assert alteredRamAccessError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamAccessError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramAccessError.clone(readOnly=False)
        assert clone != self.ramAccessError

        clone._uuid = self.ramAccessError.uuid
        clone._instantiationDatetime = self.ramAccessError.instantiationDatetime
        clone._lastModificationDatetime = self.ramAccessError.lastModificationDatetime
        assert clone == self.ramAccessError
        assert self.ramAccessError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramAccessError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamAccessError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramAccessError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramAccessError.to_dict()) == True
        assert target.checksum == self.ramAccessError.checksum
