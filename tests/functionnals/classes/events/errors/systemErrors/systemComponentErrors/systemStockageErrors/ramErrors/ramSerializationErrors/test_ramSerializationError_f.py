"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.ramSerializationError import *

class Test_ramSerializationError_f(unittest.TestCase):
    """
        functional testing class of the RamSerializationError

            attribute:
                ramSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramSerializationError(self, readOnly: bool = False):
        return RamSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="ramSerializationError",
            event="ram serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerializationError",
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
            self.ramSerializationError = self.build_ramSerializationError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramSerializationError.set_target_from_instance(source) == True
        assert self.ramSerializationError.targetId == 55
        assert self.ramSerializationError.targetClassUuid == source.uuid
        assert self.ramSerializationError.targetComponentName == source.componentName
        assert self.ramSerializationError.targetComponentType == source.componentType
        assert self.ramSerializationError.targetSystemId == source.systemId
        assert self.ramSerializationError.targetFolderPath == ""
        assert self.ramSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramSerializationError.treat() == True
        assert self.ramSerializationError.processed == True
        assert self.ramSerializationError.untreat() == True
        assert self.ramSerializationError.processed == False

        assert self.ramSerializationError.lock() == True
        assert self.ramSerializationError.set_target_from_instance(source) == False
        assert self.ramSerializationError.update({"targetId": 1}) == False
        assert self.ramSerializationError.unlock() == True
        assert self.ramSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramSerializationError
        except RamSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramSerializationError
        with self.assertRaises(RamEvent):
            raise self.ramSerializationError
        with self.assertRaises(SystemStockageSerializationError):
            raise self.ramSerializationError
        with self.assertRaises(SystemStockageError):
            raise self.ramSerializationError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramSerializationError
        with self.assertRaises(FolderSerializationError):
            raise self.ramSerializationError
        with self.assertRaises(FolderError):
            raise self.ramSerializationError
        with self.assertRaises(FolderEvent):
            raise self.ramSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise self.ramSerializationError
        with self.assertRaises(SystemComponentError):
            raise self.ramSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.ramSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.ramSerializationError
        with self.assertRaises(ClassError):
            raise self.ramSerializationError
        with self.assertRaises(ClassEvent):
            raise self.ramSerializationError
        with self.assertRaises(Error):
            raise self.ramSerializationError
        with self.assertRaises(Event):
            raise self.ramSerializationError
        with self.assertRaises(Exception):
            raise self.ramSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.ramSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamSerializationError.__init_from_bytes__(received.to_bytes())
                received = RamSerializationError.__init_from_json__(received.to_json())

        assert received == self.ramSerializationError
        assert received.checksum == self.ramSerializationError.checksum
        assert received.serializationFormat == "json"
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

        target = RamSerializationError(readOnly=False)
        assert target.from_bytes(self.ramSerializationError.to_bytes()) == True
        assert target == self.ramSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramSerializationError.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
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
            alteredRamSerializationError = RamSerializationError(readOnly=False)
            assert alteredRamSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramSerializationError.clone(readOnly=False)
        assert clone != self.ramSerializationError

        clone._uuid = self.ramSerializationError.uuid
        clone._instantiationDatetime = self.ramSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.ramSerializationError.lastModificationDatetime
        assert clone == self.ramSerializationError
        assert self.ramSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramSerializationError.to_dict()) == True
        assert target.checksum == self.ramSerializationError.checksum
