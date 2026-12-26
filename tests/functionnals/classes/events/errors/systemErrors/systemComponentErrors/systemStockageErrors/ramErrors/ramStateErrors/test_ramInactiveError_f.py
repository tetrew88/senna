"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramInactiveError import *

class Test_ramInactiveError_f(unittest.TestCase):
    """
        functional testing class of the RamInactiveError

            attribute:
                ramInactiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramInactiveError(self, readOnly: bool = False):
        return RamInactiveError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="ramInactiveError",
            event="ram inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInactiveError",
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
            self.ramInactiveError = self.build_ramInactiveError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramInactiveError.set_target_from_instance(source) == True
        assert self.ramInactiveError.targetId == 55
        assert self.ramInactiveError.targetClassUuid == source.uuid
        assert self.ramInactiveError.targetComponentName == source.componentName
        assert self.ramInactiveError.targetComponentType == source.componentType
        assert self.ramInactiveError.targetSystemId == source.systemId
        assert self.ramInactiveError.targetFolderPath == ""
        assert self.ramInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramInactiveError.treat() == True
        assert self.ramInactiveError.processed == True
        assert self.ramInactiveError.untreat() == True
        assert self.ramInactiveError.processed == False

        assert self.ramInactiveError.lock() == True
        assert self.ramInactiveError.set_target_from_instance(source) == False
        assert self.ramInactiveError.update({"targetId": 1}) == False
        assert self.ramInactiveError.unlock() == True
        assert self.ramInactiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramInactiveError
        except RamInactiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.ramInactiveError
        with self.assertRaises(RamError):
            raise self.ramInactiveError
        with self.assertRaises(RamEvent):
            raise self.ramInactiveError
        with self.assertRaises(SystemStockageInactiveError):
            raise self.ramInactiveError
        with self.assertRaises(SystemStockageStateError):
            raise self.ramInactiveError
        with self.assertRaises(SystemStockageError):
            raise self.ramInactiveError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramInactiveError
        with self.assertRaises(FolderInactiveError):
            raise self.ramInactiveError
        with self.assertRaises(FolderStateError):
            raise self.ramInactiveError
        with self.assertRaises(FolderError):
            raise self.ramInactiveError
        with self.assertRaises(FolderEvent):
            raise self.ramInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise self.ramInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.ramInactiveError
        with self.assertRaises(SystemComponentError):
            raise self.ramInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramInactiveError
        with self.assertRaises(ClassStateError):
            raise self.ramInactiveError
        with self.assertRaises(ClassStateEvent):
            raise self.ramInactiveError
        with self.assertRaises(ClassError):
            raise self.ramInactiveError
        with self.assertRaises(ClassEvent):
            raise self.ramInactiveError
        with self.assertRaises(Error):
            raise self.ramInactiveError
        with self.assertRaises(Event):
            raise self.ramInactiveError
        with self.assertRaises(Exception):
            raise self.ramInactiveError

    def test_scenario_serialization_pipeline(self):
        received = self.ramInactiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamInactiveError.__init_from_bytes__(received.to_bytes())
                received = RamInactiveError.__init_from_json__(received.to_json())

        assert received == self.ramInactiveError
        assert received.checksum == self.ramInactiveError.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = RamInactiveError(readOnly=False)
        assert target.from_bytes(self.ramInactiveError.to_bytes()) == True
        assert target == self.ramInactiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramInactiveError.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredRamInactiveError = RamInactiveError(readOnly=False)
            assert alteredRamInactiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamInactiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramInactiveError.clone(readOnly=False)
        assert clone != self.ramInactiveError

        clone._uuid = self.ramInactiveError.uuid
        clone._instantiationDatetime = self.ramInactiveError.instantiationDatetime
        clone._lastModificationDatetime = self.ramInactiveError.lastModificationDatetime
        assert clone == self.ramInactiveError
        assert self.ramInactiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramInactiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamInactiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramInactiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramInactiveError.to_dict()) == True
        assert target.checksum == self.ramInactiveError.checksum
