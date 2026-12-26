"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramLifeCycleError import *

class Test_ramLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the RamLifeCycleError

            attribute:
                ramLifeCycleError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramLifeCycleError(self, readOnly: bool = False):
        return RamLifeCycleError(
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
            eventType="ramLifeCycleError",
            event="ram life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLifeCycleError",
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
            self.ramLifeCycleError = self.build_ramLifeCycleError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramLifeCycleError.set_target_from_instance(source) == True
        assert self.ramLifeCycleError.targetId == 55
        assert self.ramLifeCycleError.targetClassUuid == source.uuid
        assert self.ramLifeCycleError.targetComponentName == source.componentName
        assert self.ramLifeCycleError.targetComponentType == source.componentType
        assert self.ramLifeCycleError.targetSystemId == source.systemId
        assert self.ramLifeCycleError.targetFolderPath == ""
        assert self.ramLifeCycleError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLifeCycleError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLifeCycleError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramLifeCycleError.treat() == True
        assert self.ramLifeCycleError.processed == True
        assert self.ramLifeCycleError.untreat() == True
        assert self.ramLifeCycleError.processed == False

        assert self.ramLifeCycleError.lock() == True
        assert self.ramLifeCycleError.set_target_from_instance(source) == False
        assert self.ramLifeCycleError.update({"targetId": 1}) == False
        assert self.ramLifeCycleError.unlock() == True
        assert self.ramLifeCycleError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramLifeCycleError
        except RamLifeCycleError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramLifeCycleError
        with self.assertRaises(RamEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemStockageError):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(FolderLifeCycleError):
            raise self.ramLifeCycleError
        with self.assertRaises(FolderError):
            raise self.ramLifeCycleError
        with self.assertRaises(FolderEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise self.ramLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise self.ramLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(ClassError):
            raise self.ramLifeCycleError
        with self.assertRaises(ClassEvent):
            raise self.ramLifeCycleError
        with self.assertRaises(Error):
            raise self.ramLifeCycleError
        with self.assertRaises(Event):
            raise self.ramLifeCycleError
        with self.assertRaises(Exception):
            raise self.ramLifeCycleError

    def test_scenario_serialization_pipeline(self):
        received = self.ramLifeCycleError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamLifeCycleError.__init_from_bytes__(received.to_bytes())
                received = RamLifeCycleError.__init_from_json__(received.to_json())

        assert received == self.ramLifeCycleError
        assert received.checksum == self.ramLifeCycleError.checksum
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

        target = RamLifeCycleError(readOnly=False)
        assert target.from_bytes(self.ramLifeCycleError.to_bytes()) == True
        assert target == self.ramLifeCycleError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramLifeCycleError.to_dict()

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
            alteredRamLifeCycleError = RamLifeCycleError(readOnly=False)
            assert alteredRamLifeCycleError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamLifeCycleError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramLifeCycleError.clone(readOnly=False)
        assert clone != self.ramLifeCycleError

        clone._uuid = self.ramLifeCycleError.uuid
        clone._instantiationDatetime = self.ramLifeCycleError.instantiationDatetime
        clone._lastModificationDatetime = self.ramLifeCycleError.lastModificationDatetime
        assert clone == self.ramLifeCycleError
        assert self.ramLifeCycleError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramLifeCycleError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamLifeCycleError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramLifeCycleError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramLifeCycleError.to_dict()) == True
        assert target.checksum == self.ramLifeCycleError.checksum
