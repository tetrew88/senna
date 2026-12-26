"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageReadOnlyError import *

class Test_systemStockageReadOnlyError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageReadOnlyError

            attribute:
                systemStockageReadOnlyError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageReadOnlyError(self, readOnly: bool = False):
        return SystemStockageReadOnlyError(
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
            eventType="systemStockageReadOnlyError",
            event="system stockage read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageReadOnlyError",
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
            self.systemStockageReadOnlyError = self.build_systemStockageReadOnlyError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageReadOnlyError.set_target_from_instance(source) == True
        assert self.systemStockageReadOnlyError.targetId == 55
        assert self.systemStockageReadOnlyError.targetClassUuid == source.uuid
        assert self.systemStockageReadOnlyError.targetComponentName == source.componentName
        assert self.systemStockageReadOnlyError.targetComponentType == source.componentType
        assert self.systemStockageReadOnlyError.targetSystemId == source.systemId
        assert self.systemStockageReadOnlyError.targetFolderPath == source.folderPath
        assert self.systemStockageReadOnlyError.targetFolderName == source.folderName
        assert self.systemStockageReadOnlyError.targetFolderSize == source.folderSize
        assert self.systemStockageReadOnlyError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageReadOnlyError.treat() == True
        assert self.systemStockageReadOnlyError.processed == True
        assert self.systemStockageReadOnlyError.untreat() == True
        assert self.systemStockageReadOnlyError.processed == False

        assert self.systemStockageReadOnlyError.lock() == True
        assert self.systemStockageReadOnlyError.set_target_from_instance(source) == False
        assert self.systemStockageReadOnlyError.update({"targetId": 1}) == False
        assert self.systemStockageReadOnlyError.unlock() == True
        assert self.systemStockageReadOnlyError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageReadOnlyError
        except SystemStockageReadOnlyError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(FolderReadOnlyError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(FolderStateError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(FolderError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(FolderEvent):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(ClassStateError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(ClassError):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(ClassEvent):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(Error):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(Event):
            raise self.systemStockageReadOnlyError
        with self.assertRaises(Exception):
            raise self.systemStockageReadOnlyError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageReadOnlyError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageReadOnlyError.__init_from_bytes__(received.to_bytes())
                received = SystemStockageReadOnlyError.__init_from_json__(received.to_json())

        assert received == self.systemStockageReadOnlyError
        assert received.checksum == self.systemStockageReadOnlyError.checksum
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

        target = SystemStockageReadOnlyError(readOnly=False)
        assert target.from_bytes(self.systemStockageReadOnlyError.to_bytes()) == True
        assert target == self.systemStockageReadOnlyError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageReadOnlyError.to_dict()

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
            alteredSystemStockageReadOnlyError = SystemStockageReadOnlyError(readOnly=False)
            assert alteredSystemStockageReadOnlyError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageReadOnlyError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageReadOnlyError.clone(readOnly=False)
        assert clone != self.systemStockageReadOnlyError

        clone._uuid = self.systemStockageReadOnlyError.uuid
        clone._instantiationDatetime = self.systemStockageReadOnlyError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageReadOnlyError.lastModificationDatetime
        assert clone == self.systemStockageReadOnlyError
        assert self.systemStockageReadOnlyError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageReadOnlyError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageReadOnlyError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageReadOnlyError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageReadOnlyError.to_dict()) == True
        assert target.checksum == self.systemStockageReadOnlyError.checksum
