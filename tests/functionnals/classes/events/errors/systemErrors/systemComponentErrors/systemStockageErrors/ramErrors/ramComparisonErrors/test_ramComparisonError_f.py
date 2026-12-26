"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.ramComparisonError import *

class Test_ramComparisonError_f(unittest.TestCase):
    """
        functional testing class of the RamComparisonError

            attribute:
                ramComparisonError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramComparisonError(self, readOnly: bool = False):
        return RamComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="ramComparisonError",
            event="ram comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamComparisonError",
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
            self.ramComparisonError = self.build_ramComparisonError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramComparisonError.set_target_from_instance(source) == True
        assert self.ramComparisonError.targetId == 55
        assert self.ramComparisonError.targetClassUuid == source.uuid
        assert self.ramComparisonError.targetComponentName == source.componentName
        assert self.ramComparisonError.targetComponentType == source.componentType
        assert self.ramComparisonError.targetSystemId == source.systemId
        assert self.ramComparisonError.targetFolderPath == ""
        assert self.ramComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramComparisonError.treat() == True
        assert self.ramComparisonError.processed == True
        assert self.ramComparisonError.untreat() == True
        assert self.ramComparisonError.processed == False

        assert self.ramComparisonError.lock() == True
        assert self.ramComparisonError.set_target_from_instance(source) == False
        assert self.ramComparisonError.update({"targetId": 1}) == False
        assert self.ramComparisonError.unlock() == True
        assert self.ramComparisonError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramComparisonError
        except RamComparisonError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramComparisonError
        with self.assertRaises(RamEvent):
            raise self.ramComparisonError
        with self.assertRaises(SystemStockageComparisonError):
            raise self.ramComparisonError
        with self.assertRaises(SystemStockageError):
            raise self.ramComparisonError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramComparisonError
        with self.assertRaises(FolderComparisonError):
            raise self.ramComparisonError
        with self.assertRaises(FolderError):
            raise self.ramComparisonError
        with self.assertRaises(FolderEvent):
            raise self.ramComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise self.ramComparisonError
        with self.assertRaises(SystemComponentError):
            raise self.ramComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramComparisonError
        with self.assertRaises(ClassComparisonError):
            raise self.ramComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise self.ramComparisonError
        with self.assertRaises(ClassError):
            raise self.ramComparisonError
        with self.assertRaises(ClassEvent):
            raise self.ramComparisonError
        with self.assertRaises(Error):
            raise self.ramComparisonError
        with self.assertRaises(Event):
            raise self.ramComparisonError
        with self.assertRaises(Exception):
            raise self.ramComparisonError

    def test_scenario_serialization_pipeline(self):
        received = self.ramComparisonError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamComparisonError.__init_from_bytes__(received.to_bytes())
                received = RamComparisonError.__init_from_json__(received.to_json())

        assert received == self.ramComparisonError
        assert received.checksum == self.ramComparisonError.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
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

        target = RamComparisonError(readOnly=False)
        assert target.from_bytes(self.ramComparisonError.to_bytes()) == True
        assert target == self.ramComparisonError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramComparisonError.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
            alteredRamComparisonError = RamComparisonError(readOnly=False)
            assert alteredRamComparisonError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamComparisonError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramComparisonError.clone(readOnly=False)
        assert clone != self.ramComparisonError

        clone._uuid = self.ramComparisonError.uuid
        clone._instantiationDatetime = self.ramComparisonError.instantiationDatetime
        clone._lastModificationDatetime = self.ramComparisonError.lastModificationDatetime
        assert clone == self.ramComparisonError
        assert self.ramComparisonError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramComparisonError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamComparisonError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramComparisonError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramComparisonError.to_dict()) == True
        assert target.checksum == self.ramComparisonError.checksum
