"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramUnlockedError import *

class Test_ramUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the RamUnlockedError

            attribute:
                ramUnlockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramUnlockedError(self, readOnly: bool = False):
        return RamUnlockedError(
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
            eventType="ramUnlockedError",
            event="ram unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUnlockedError",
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
            self.ramUnlockedError = self.build_ramUnlockedError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramUnlockedError.set_target_from_instance(source) == True
        assert self.ramUnlockedError.targetId == 55
        assert self.ramUnlockedError.targetClassUuid == source.uuid
        assert self.ramUnlockedError.targetComponentName == source.componentName
        assert self.ramUnlockedError.targetComponentType == source.componentType
        assert self.ramUnlockedError.targetSystemId == source.systemId
        assert self.ramUnlockedError.targetFolderPath == ""
        assert self.ramUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramUnlockedError.treat() == True
        assert self.ramUnlockedError.processed == True
        assert self.ramUnlockedError.untreat() == True
        assert self.ramUnlockedError.processed == False

        assert self.ramUnlockedError.lock() == True
        assert self.ramUnlockedError.set_target_from_instance(source) == False
        assert self.ramUnlockedError.update({"targetId": 1}) == False
        assert self.ramUnlockedError.unlock() == True
        assert self.ramUnlockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramUnlockedError
        except RamUnlockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.ramUnlockedError
        with self.assertRaises(RamError):
            raise self.ramUnlockedError
        with self.assertRaises(RamEvent):
            raise self.ramUnlockedError
        with self.assertRaises(SystemStockageUnlockedError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemStockageStateError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemStockageError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramUnlockedError
        with self.assertRaises(FolderUnlockedError):
            raise self.ramUnlockedError
        with self.assertRaises(FolderStateError):
            raise self.ramUnlockedError
        with self.assertRaises(FolderError):
            raise self.ramUnlockedError
        with self.assertRaises(FolderEvent):
            raise self.ramUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemComponentError):
            raise self.ramUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramUnlockedError
        with self.assertRaises(ClassStateError):
            raise self.ramUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise self.ramUnlockedError
        with self.assertRaises(ClassError):
            raise self.ramUnlockedError
        with self.assertRaises(ClassEvent):
            raise self.ramUnlockedError
        with self.assertRaises(Error):
            raise self.ramUnlockedError
        with self.assertRaises(Event):
            raise self.ramUnlockedError
        with self.assertRaises(Exception):
            raise self.ramUnlockedError

    def test_scenario_serialization_pipeline(self):
        received = self.ramUnlockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamUnlockedError.__init_from_bytes__(received.to_bytes())
                received = RamUnlockedError.__init_from_json__(received.to_json())

        assert received == self.ramUnlockedError
        assert received.checksum == self.ramUnlockedError.checksum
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

        target = RamUnlockedError(readOnly=False)
        assert target.from_bytes(self.ramUnlockedError.to_bytes()) == True
        assert target == self.ramUnlockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramUnlockedError.to_dict()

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
            alteredRamUnlockedError = RamUnlockedError(readOnly=False)
            assert alteredRamUnlockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamUnlockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramUnlockedError.clone(readOnly=False)
        assert clone != self.ramUnlockedError

        clone._uuid = self.ramUnlockedError.uuid
        clone._instantiationDatetime = self.ramUnlockedError.instantiationDatetime
        clone._lastModificationDatetime = self.ramUnlockedError.lastModificationDatetime
        assert clone == self.ramUnlockedError
        assert self.ramUnlockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramUnlockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamUnlockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramUnlockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramUnlockedError.to_dict()) == True
        assert target.checksum == self.ramUnlockedError.checksum
