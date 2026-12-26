"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramExpiredError import *

class Test_ramExpiredError_f(unittest.TestCase):
    """
        functional testing class of the RamExpiredError

            attribute:
                ramExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramExpiredError(self, readOnly: bool = False):
        return RamExpiredError(
            id=1,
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
            eventType="ramExpiredError",
            event="ram expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamExpiredError",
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
            self.ramExpiredError = self.build_ramExpiredError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramExpiredError.set_target_from_instance(source) == True
        assert self.ramExpiredError.targetId == 55
        assert self.ramExpiredError.targetClassUuid == source.uuid
        assert self.ramExpiredError.targetComponentName == source.componentName
        assert self.ramExpiredError.targetComponentType == source.componentType
        assert self.ramExpiredError.targetSystemId == source.systemId
        assert self.ramExpiredError.targetFolderPath == ""
        assert self.ramExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramExpiredError.treat() == True
        assert self.ramExpiredError.processed == True
        assert self.ramExpiredError.untreat() == True
        assert self.ramExpiredError.processed == False

        assert self.ramExpiredError.lock() == True
        assert self.ramExpiredError.set_target_from_instance(source) == False
        assert self.ramExpiredError.update({"targetId": 1}) == False
        assert self.ramExpiredError.unlock() == True
        assert self.ramExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramExpiredError
        except RamExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.ramExpiredError
        with self.assertRaises(RamError):
            raise self.ramExpiredError
        with self.assertRaises(RamEvent):
            raise self.ramExpiredError
        with self.assertRaises(SystemStockageExpiredError):
            raise self.ramExpiredError
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.ramExpiredError
        with self.assertRaises(SystemStockageError):
            raise self.ramExpiredError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramExpiredError
        with self.assertRaises(FolderExpiredError):
            raise self.ramExpiredError
        with self.assertRaises(FolderLifeCycleError):
            raise self.ramExpiredError
        with self.assertRaises(FolderError):
            raise self.ramExpiredError
        with self.assertRaises(FolderEvent):
            raise self.ramExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise self.ramExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.ramExpiredError
        with self.assertRaises(SystemComponentError):
            raise self.ramExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.ramExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramExpiredError
        with self.assertRaises(ClassError):
            raise self.ramExpiredError
        with self.assertRaises(ClassEvent):
            raise self.ramExpiredError
        with self.assertRaises(Error):
            raise self.ramExpiredError
        with self.assertRaises(Event):
            raise self.ramExpiredError
        with self.assertRaises(Exception):
            raise self.ramExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.ramExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamExpiredError.__init_from_bytes__(received.to_bytes())
                received = RamExpiredError.__init_from_json__(received.to_json())

        assert received == self.ramExpiredError
        assert received.checksum == self.ramExpiredError.checksum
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

        target = RamExpiredError(readOnly=False)
        assert target.from_bytes(self.ramExpiredError.to_bytes()) == True
        assert target == self.ramExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramExpiredError.to_dict()

        for key, alteredValue in [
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
            alteredRamExpiredError = RamExpiredError(readOnly=False)
            assert alteredRamExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramExpiredError.clone(readOnly=False)
        assert clone != self.ramExpiredError

        clone._uuid = self.ramExpiredError.uuid
        clone._instantiationDatetime = self.ramExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.ramExpiredError.lastModificationDatetime
        assert clone == self.ramExpiredError
        assert self.ramExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramExpiredError.to_dict()) == True
        assert target.checksum == self.ramExpiredError.checksum
