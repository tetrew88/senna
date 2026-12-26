"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramReadOnlyError import *

class Test_ramReadOnlyError_f(unittest.TestCase):
    """
        functional testing class of the RamReadOnlyError

            attribute:
                ramReadOnlyError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramReadOnlyError(self, readOnly: bool = False):
        return RamReadOnlyError(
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
            eventType="ramReadOnlyError",
            event="ram read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamReadOnlyError",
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
            self.ramReadOnlyError = self.build_ramReadOnlyError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramReadOnlyError.set_target_from_instance(source) == True
        assert self.ramReadOnlyError.targetId == 55
        assert self.ramReadOnlyError.targetClassUuid == source.uuid
        assert self.ramReadOnlyError.targetComponentName == source.componentName
        assert self.ramReadOnlyError.targetComponentType == source.componentType
        assert self.ramReadOnlyError.targetSystemId == source.systemId
        assert self.ramReadOnlyError.targetFolderPath == ""
        assert self.ramReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramReadOnlyError.treat() == True
        assert self.ramReadOnlyError.processed == True
        assert self.ramReadOnlyError.untreat() == True
        assert self.ramReadOnlyError.processed == False

        assert self.ramReadOnlyError.lock() == True
        assert self.ramReadOnlyError.set_target_from_instance(source) == False
        assert self.ramReadOnlyError.update({"targetId": 1}) == False
        assert self.ramReadOnlyError.unlock() == True
        assert self.ramReadOnlyError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramReadOnlyError
        except RamReadOnlyError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.ramReadOnlyError
        with self.assertRaises(RamError):
            raise self.ramReadOnlyError
        with self.assertRaises(RamEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemStockageReadOnlyError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemStockageStateError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemStockageError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(FolderReadOnlyError):
            raise self.ramReadOnlyError
        with self.assertRaises(FolderStateError):
            raise self.ramReadOnlyError
        with self.assertRaises(FolderError):
            raise self.ramReadOnlyError
        with self.assertRaises(FolderEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise self.ramReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(ClassStateError):
            raise self.ramReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(ClassError):
            raise self.ramReadOnlyError
        with self.assertRaises(ClassEvent):
            raise self.ramReadOnlyError
        with self.assertRaises(Error):
            raise self.ramReadOnlyError
        with self.assertRaises(Event):
            raise self.ramReadOnlyError
        with self.assertRaises(Exception):
            raise self.ramReadOnlyError

    def test_scenario_serialization_pipeline(self):
        received = self.ramReadOnlyError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamReadOnlyError.__init_from_bytes__(received.to_bytes())
                received = RamReadOnlyError.__init_from_json__(received.to_json())

        assert received == self.ramReadOnlyError
        assert received.checksum == self.ramReadOnlyError.checksum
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

        target = RamReadOnlyError(readOnly=False)
        assert target.from_bytes(self.ramReadOnlyError.to_bytes()) == True
        assert target == self.ramReadOnlyError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramReadOnlyError.to_dict()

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
            alteredRamReadOnlyError = RamReadOnlyError(readOnly=False)
            assert alteredRamReadOnlyError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamReadOnlyError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramReadOnlyError.clone(readOnly=False)
        assert clone != self.ramReadOnlyError

        clone._uuid = self.ramReadOnlyError.uuid
        clone._instantiationDatetime = self.ramReadOnlyError.instantiationDatetime
        clone._lastModificationDatetime = self.ramReadOnlyError.lastModificationDatetime
        assert clone == self.ramReadOnlyError
        assert self.ramReadOnlyError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramReadOnlyError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamReadOnlyError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramReadOnlyError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramReadOnlyError.to_dict()) == True
        assert target.checksum == self.ramReadOnlyError.checksum
