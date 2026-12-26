"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRamTimeToLive import *

class Test_failedUpdateRamTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamTimeToLive

            attribute:
                failedUpdateRamTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateRamTimeToLive(self, readOnly: bool = False):
        return FailedUpdateRamTimeToLive(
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
            eventType="failedUpdateRamTimeToLive",
            event="failed update ram time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamTimeToLive",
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
            self.failedUpdateRamTimeToLive = self.build_failedUpdateRamTimeToLive()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateRamTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateRamTimeToLive.targetId == 55
        assert self.failedUpdateRamTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateRamTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateRamTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateRamTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateRamTimeToLive.targetFolderPath == ""
        assert self.failedUpdateRamTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedUpdateRamTimeToLive.treat() == True
        assert self.failedUpdateRamTimeToLive.processed == True
        assert self.failedUpdateRamTimeToLive.untreat() == True
        assert self.failedUpdateRamTimeToLive.processed == False

        assert self.failedUpdateRamTimeToLive.lock() == True
        assert self.failedUpdateRamTimeToLive.set_target_from_instance(source) == False
        assert self.failedUpdateRamTimeToLive.update({"targetId": 1}) == False
        assert self.failedUpdateRamTimeToLive.unlock() == True
        assert self.failedUpdateRamTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateRamTimeToLive
        except FailedUpdateRamTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(RamError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(RamEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateSystemStockageTimeToLive):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateFolderTimeToLive):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FolderError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FolderEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(Error):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(Event):
            raise self.failedUpdateRamTimeToLive
        with self.assertRaises(Exception):
            raise self.failedUpdateRamTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateRamTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateRamTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateRamTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedUpdateRamTimeToLive
        assert received.checksum == self.failedUpdateRamTimeToLive.checksum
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

        target = FailedUpdateRamTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedUpdateRamTimeToLive.to_bytes()) == True
        assert target == self.failedUpdateRamTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateRamTimeToLive.to_dict()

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
            alteredFailedUpdateRamTimeToLive = FailedUpdateRamTimeToLive(readOnly=False)
            assert alteredFailedUpdateRamTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateRamTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateRamTimeToLive.clone(readOnly=False)
        assert clone != self.failedUpdateRamTimeToLive

        clone._uuid = self.failedUpdateRamTimeToLive.uuid
        clone._instantiationDatetime = self.failedUpdateRamTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateRamTimeToLive.lastModificationDatetime
        assert clone == self.failedUpdateRamTimeToLive
        assert self.failedUpdateRamTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateRamTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateRamTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateRamTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateRamTimeToLive.to_dict()) == True
        assert target.checksum == self.failedUpdateRamTimeToLive.checksum
