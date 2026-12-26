"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramPriorityError import *

class Test_ramPriorityError_f(unittest.TestCase):
    """
        functional testing class of the RamPriorityError

            attribute:
                ramPriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramPriorityError(self, readOnly: bool = False):
        return RamPriorityError(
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
            eventType="ramPriorityError",
            event="ram priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamPriorityError",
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
            self.ramPriorityError = self.build_ramPriorityError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramPriorityError.set_target_from_instance(source) == True
        assert self.ramPriorityError.targetId == 55
        assert self.ramPriorityError.targetClassUuid == source.uuid
        assert self.ramPriorityError.targetComponentName == source.componentName
        assert self.ramPriorityError.targetComponentType == source.componentType
        assert self.ramPriorityError.targetSystemId == source.systemId
        assert self.ramPriorityError.targetFolderPath == ""
        assert self.ramPriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramPriorityError.treat() == True
        assert self.ramPriorityError.processed == True
        assert self.ramPriorityError.untreat() == True
        assert self.ramPriorityError.processed == False

        assert self.ramPriorityError.lock() == True
        assert self.ramPriorityError.set_target_from_instance(source) == False
        assert self.ramPriorityError.update({"targetId": 1}) == False
        assert self.ramPriorityError.unlock() == True
        assert self.ramPriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramPriorityError
        except RamPriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.ramPriorityError
        with self.assertRaises(RamError):
            raise self.ramPriorityError
        with self.assertRaises(RamEvent):
            raise self.ramPriorityError
        with self.assertRaises(SystemStockagePriorityError):
            raise self.ramPriorityError
        with self.assertRaises(SystemStockageStateError):
            raise self.ramPriorityError
        with self.assertRaises(SystemStockageError):
            raise self.ramPriorityError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramPriorityError
        with self.assertRaises(FolderPriorityError):
            raise self.ramPriorityError
        with self.assertRaises(FolderStateError):
            raise self.ramPriorityError
        with self.assertRaises(FolderError):
            raise self.ramPriorityError
        with self.assertRaises(FolderEvent):
            raise self.ramPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise self.ramPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise self.ramPriorityError
        with self.assertRaises(SystemComponentError):
            raise self.ramPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramPriorityError
        with self.assertRaises(ClassStateError):
            raise self.ramPriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.ramPriorityError
        with self.assertRaises(ClassError):
            raise self.ramPriorityError
        with self.assertRaises(ClassEvent):
            raise self.ramPriorityError
        with self.assertRaises(Error):
            raise self.ramPriorityError
        with self.assertRaises(Event):
            raise self.ramPriorityError
        with self.assertRaises(Exception):
            raise self.ramPriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.ramPriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamPriorityError.__init_from_bytes__(received.to_bytes())
                received = RamPriorityError.__init_from_json__(received.to_json())

        assert received == self.ramPriorityError
        assert received.checksum == self.ramPriorityError.checksum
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

        target = RamPriorityError(readOnly=False)
        assert target.from_bytes(self.ramPriorityError.to_bytes()) == True
        assert target == self.ramPriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramPriorityError.to_dict()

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
            alteredRamPriorityError = RamPriorityError(readOnly=False)
            assert alteredRamPriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamPriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramPriorityError.clone(readOnly=False)
        assert clone != self.ramPriorityError

        clone._uuid = self.ramPriorityError.uuid
        clone._instantiationDatetime = self.ramPriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.ramPriorityError.lastModificationDatetime
        assert clone == self.ramPriorityError
        assert self.ramPriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramPriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamPriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramPriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramPriorityError.to_dict()) == True
        assert target.checksum == self.ramPriorityError.checksum
