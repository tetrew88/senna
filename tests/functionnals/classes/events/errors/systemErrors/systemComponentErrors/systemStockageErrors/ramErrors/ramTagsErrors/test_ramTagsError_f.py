"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.ramTagsError import *

class Test_ramTagsError_f(unittest.TestCase):
    """
        functional testing class of the RamTagsError

            attribute:
                ramTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramTagsError(self, readOnly: bool = False):
        return RamTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="ramTagsError",
            event="ram tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagsError",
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
            self.ramTagsError = self.build_ramTagsError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramTagsError.set_target_from_instance(source) == True
        assert self.ramTagsError.targetId == 55
        assert self.ramTagsError.targetClassUuid == source.uuid
        assert self.ramTagsError.targetComponentName == source.componentName
        assert self.ramTagsError.targetComponentType == source.componentType
        assert self.ramTagsError.targetSystemId == source.systemId
        assert self.ramTagsError.targetFolderPath == ""
        assert self.ramTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramTagsError.treat() == True
        assert self.ramTagsError.processed == True
        assert self.ramTagsError.untreat() == True
        assert self.ramTagsError.processed == False

        assert self.ramTagsError.lock() == True
        assert self.ramTagsError.set_target_from_instance(source) == False
        assert self.ramTagsError.update({"targetId": 1}) == False
        assert self.ramTagsError.unlock() == True
        assert self.ramTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramTagsError
        except RamTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramTagsError
        with self.assertRaises(RamEvent):
            raise self.ramTagsError
        with self.assertRaises(SystemStockageTagsError):
            raise self.ramTagsError
        with self.assertRaises(SystemStockageError):
            raise self.ramTagsError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramTagsError
        with self.assertRaises(FolderTagsError):
            raise self.ramTagsError
        with self.assertRaises(FolderError):
            raise self.ramTagsError
        with self.assertRaises(FolderEvent):
            raise self.ramTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise self.ramTagsError
        with self.assertRaises(SystemComponentError):
            raise self.ramTagsError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramTagsError
        with self.assertRaises(ClassTagsError):
            raise self.ramTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.ramTagsError
        with self.assertRaises(ClassError):
            raise self.ramTagsError
        with self.assertRaises(ClassEvent):
            raise self.ramTagsError
        with self.assertRaises(Error):
            raise self.ramTagsError
        with self.assertRaises(Event):
            raise self.ramTagsError
        with self.assertRaises(Exception):
            raise self.ramTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.ramTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamTagsError.__init_from_bytes__(received.to_bytes())
                received = RamTagsError.__init_from_json__(received.to_json())

        assert received == self.ramTagsError
        assert received.checksum == self.ramTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = RamTagsError(readOnly=False)
        assert target.from_bytes(self.ramTagsError.to_bytes()) == True
        assert target == self.ramTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredRamTagsError = RamTagsError(readOnly=False)
            assert alteredRamTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramTagsError.clone(readOnly=False)
        assert clone != self.ramTagsError

        clone._uuid = self.ramTagsError.uuid
        clone._instantiationDatetime = self.ramTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.ramTagsError.lastModificationDatetime
        assert clone == self.ramTagsError
        assert self.ramTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramTagsError.to_dict()) == True
        assert target.checksum == self.ramTagsError.checksum
