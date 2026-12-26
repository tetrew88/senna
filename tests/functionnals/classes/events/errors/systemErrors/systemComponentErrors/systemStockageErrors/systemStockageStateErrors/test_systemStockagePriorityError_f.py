"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockagePriorityError import *

class Test_systemStockagePriorityError_f(unittest.TestCase):
    """
        functional testing class of the SystemStockagePriorityError

            attribute:
                systemStockagePriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockagePriorityError(self, readOnly: bool = False):
        return SystemStockagePriorityError(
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
            eventType="systemStockagePriorityError",
            event="system stockage priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockagePriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockagePriorityError",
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
            self.systemStockagePriorityError = self.build_systemStockagePriorityError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockagePriorityError.set_target_from_instance(source) == True
        assert self.systemStockagePriorityError.targetId == 55
        assert self.systemStockagePriorityError.targetClassUuid == source.uuid
        assert self.systemStockagePriorityError.targetComponentName == source.componentName
        assert self.systemStockagePriorityError.targetComponentType == source.componentType
        assert self.systemStockagePriorityError.targetSystemId == source.systemId
        assert self.systemStockagePriorityError.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityError.targetFolderName == source.folderName
        assert self.systemStockagePriorityError.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockagePriorityError.treat() == True
        assert self.systemStockagePriorityError.processed == True
        assert self.systemStockagePriorityError.untreat() == True
        assert self.systemStockagePriorityError.processed == False

        assert self.systemStockagePriorityError.lock() == True
        assert self.systemStockagePriorityError.set_target_from_instance(source) == False
        assert self.systemStockagePriorityError.update({"targetId": 1}) == False
        assert self.systemStockagePriorityError.unlock() == True
        assert self.systemStockagePriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockagePriorityError
        except SystemStockagePriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageStateError):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemStockageError):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockagePriorityError
        with self.assertRaises(FolderPriorityError):
            raise self.systemStockagePriorityError
        with self.assertRaises(FolderStateError):
            raise self.systemStockagePriorityError
        with self.assertRaises(FolderError):
            raise self.systemStockagePriorityError
        with self.assertRaises(FolderEvent):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemComponentStateError):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemComponentError):
            raise self.systemStockagePriorityError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockagePriorityError
        with self.assertRaises(ClassStateError):
            raise self.systemStockagePriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.systemStockagePriorityError
        with self.assertRaises(ClassError):
            raise self.systemStockagePriorityError
        with self.assertRaises(ClassEvent):
            raise self.systemStockagePriorityError
        with self.assertRaises(Error):
            raise self.systemStockagePriorityError
        with self.assertRaises(Event):
            raise self.systemStockagePriorityError
        with self.assertRaises(Exception):
            raise self.systemStockagePriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockagePriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockagePriorityError.__init_from_bytes__(received.to_bytes())
                received = SystemStockagePriorityError.__init_from_json__(received.to_json())

        assert received == self.systemStockagePriorityError
        assert received.checksum == self.systemStockagePriorityError.checksum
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

        target = SystemStockagePriorityError(readOnly=False)
        assert target.from_bytes(self.systemStockagePriorityError.to_bytes()) == True
        assert target == self.systemStockagePriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockagePriorityError.to_dict()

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
            alteredSystemStockagePriorityError = SystemStockagePriorityError(readOnly=False)
            assert alteredSystemStockagePriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockagePriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockagePriorityError.clone(readOnly=False)
        assert clone != self.systemStockagePriorityError

        clone._uuid = self.systemStockagePriorityError.uuid
        clone._instantiationDatetime = self.systemStockagePriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockagePriorityError.lastModificationDatetime
        assert clone == self.systemStockagePriorityError
        assert self.systemStockagePriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockagePriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockagePriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockagePriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockagePriorityError.to_dict()) == True
        assert target.checksum == self.systemStockagePriorityError.checksum
