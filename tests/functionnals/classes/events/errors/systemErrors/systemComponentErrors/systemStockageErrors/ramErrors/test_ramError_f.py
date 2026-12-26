"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramError import *
from classes.systems.systemComponents.systemStockages.mainRam import *

class Test_ramError_f(unittest.TestCase):
    """
        functional testing class of the RamError

            attribute:
                ramError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_ramError(self, readOnly: bool = False):
        return RamError(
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
            eventType="ramError",
            event="ram error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamError",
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
            self.ramError = self.build_ramError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramError.set_target_from_instance(source) == True
        assert self.ramError.targetId == 55
        assert self.ramError.targetClassUuid == source.uuid
        assert self.ramError.targetComponentName == source.componentName
        assert self.ramError.targetComponentType == source.componentType
        assert self.ramError.targetSystemId == source.systemId
        assert self.ramError.targetFolderPath == ""
        assert self.ramError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramError.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramError.treat() == True
        assert self.ramError.processed == True
        assert self.ramError.untreat() == True
        assert self.ramError.processed == False

        assert self.ramError.lock() == True
        assert self.ramError.set_target_from_instance(source) == False
        assert self.ramError.update({"targetId": 1}) == False
        assert self.ramError.unlock() == True
        assert self.ramError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramError
        except RamError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.ramError
        with self.assertRaises(FolderError):
            raise self.ramError
        with self.assertRaises(SystemComponentError):
            raise self.ramError
        with self.assertRaises(ClassError):
            raise self.ramError
        with self.assertRaises(Error):
            raise self.ramError
        with self.assertRaises(RamEvent):
            raise self.ramError
        with self.assertRaises(SystemStockageEvent):
            raise self.ramError
        with self.assertRaises(FolderEvent):
            raise self.ramError
        with self.assertRaises(SystemComponentEvent):
            raise self.ramError
        with self.assertRaises(ClassEvent):
            raise self.ramError
        with self.assertRaises(Event):
            raise self.ramError
        with self.assertRaises(Exception):
            raise self.ramError

    def test_scenario_serialization_pipeline(self):
        received = self.ramError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamError.__init_from_bytes__(received.to_bytes())
                received = RamError.__init_from_json__(received.to_json())

        assert received == self.ramError
        assert received.checksum == self.ramError.checksum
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

        target = RamError(readOnly=False)
        assert target.from_bytes(self.ramError.to_bytes()) == True
        assert target == self.ramError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramError.to_dict()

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
            alteredRamError = RamError(readOnly=False)
            assert alteredRamError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramError.clone(readOnly=False)
        assert clone != self.ramError

        clone._uuid = self.ramError.uuid
        clone._instantiationDatetime = self.ramError.instantiationDatetime
        clone._lastModificationDatetime = self.ramError.lastModificationDatetime
        assert clone == self.ramError
        assert self.ramError.diff(clone) == {}

        clone.targetId = 88
        assert self.ramError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamError(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramError.to_dict()) == True
        assert target.checksum == self.ramError.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainRam(id=70)
        assert self.ramError.set_target_from_instance(mainInstance) == True
        assert self.ramError.targetId == 70
        assert self.ramError.targetClassName == "MainRam"
        assert self.ramError.isConform == True
