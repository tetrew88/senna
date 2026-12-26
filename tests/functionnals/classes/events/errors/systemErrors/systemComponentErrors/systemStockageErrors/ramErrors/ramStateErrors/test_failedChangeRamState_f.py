"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamState import *

class Test_failedChangeRamState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeRamState

            attribute:
                failedChangeRamState: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeRamState(self, readOnly: bool = False):
        return FailedChangeRamState(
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
            eventType="failedChangeRamState",
            event="failed change ram state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeRamState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeRamState",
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
            self.failedChangeRamState = self.build_failedChangeRamState()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeRamState.set_target_from_instance(source) == True
        assert self.failedChangeRamState.targetId == 55
        assert self.failedChangeRamState.targetClassUuid == source.uuid
        assert self.failedChangeRamState.targetComponentName == source.componentName
        assert self.failedChangeRamState.targetComponentType == source.componentType
        assert self.failedChangeRamState.targetSystemId == source.systemId
        assert self.failedChangeRamState.targetFolderPath == ""
        assert self.failedChangeRamState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamState.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedChangeRamState.treat() == True
        assert self.failedChangeRamState.processed == True
        assert self.failedChangeRamState.untreat() == True
        assert self.failedChangeRamState.processed == False

        assert self.failedChangeRamState.lock() == True
        assert self.failedChangeRamState.set_target_from_instance(source) == False
        assert self.failedChangeRamState.update({"targetId": 1}) == False
        assert self.failedChangeRamState.unlock() == True
        assert self.failedChangeRamState.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeRamState
        except FailedChangeRamState as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.failedChangeRamState
        with self.assertRaises(RamError):
            raise self.failedChangeRamState
        with self.assertRaises(RamEvent):
            raise self.failedChangeRamState
        with self.assertRaises(FailedChangeSystemStockageState):
            raise self.failedChangeRamState
        with self.assertRaises(SystemStockageStateError):
            raise self.failedChangeRamState
        with self.assertRaises(SystemStockageError):
            raise self.failedChangeRamState
        with self.assertRaises(SystemStockageEvent):
            raise self.failedChangeRamState
        with self.assertRaises(FailedChangeFolderState):
            raise self.failedChangeRamState
        with self.assertRaises(FolderStateError):
            raise self.failedChangeRamState
        with self.assertRaises(FolderError):
            raise self.failedChangeRamState
        with self.assertRaises(FolderEvent):
            raise self.failedChangeRamState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise self.failedChangeRamState
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeRamState
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeRamState
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeRamState
        with self.assertRaises(ClassStateError):
            raise self.failedChangeRamState
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeRamState
        with self.assertRaises(ClassError):
            raise self.failedChangeRamState
        with self.assertRaises(ClassEvent):
            raise self.failedChangeRamState
        with self.assertRaises(Error):
            raise self.failedChangeRamState
        with self.assertRaises(Event):
            raise self.failedChangeRamState
        with self.assertRaises(Exception):
            raise self.failedChangeRamState

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeRamState

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeRamState.__init_from_bytes__(received.to_bytes())
                received = FailedChangeRamState.__init_from_json__(received.to_json())

        assert received == self.failedChangeRamState
        assert received.checksum == self.failedChangeRamState.checksum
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

        target = FailedChangeRamState(readOnly=False)
        assert target.from_bytes(self.failedChangeRamState.to_bytes()) == True
        assert target == self.failedChangeRamState

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeRamState.to_dict()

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
            alteredFailedChangeRamState = FailedChangeRamState(readOnly=False)
            assert alteredFailedChangeRamState.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeRamState.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeRamState.clone(readOnly=False)
        assert clone != self.failedChangeRamState

        clone._uuid = self.failedChangeRamState.uuid
        clone._instantiationDatetime = self.failedChangeRamState.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeRamState.lastModificationDatetime
        assert clone == self.failedChangeRamState
        assert self.failedChangeRamState.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeRamState.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeRamState(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeRamState.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeRamState.to_dict()) == True
        assert target.checksum == self.failedChangeRamState.checksum
