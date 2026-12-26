"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedRefreshRam import *

class Test_failedRefreshRam_f(unittest.TestCase):
    """
        functional testing class of the FailedRefreshRam

            attribute:
                failedRefreshRam: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRefreshRam(self, readOnly: bool = False):
        return FailedRefreshRam(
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
            eventType="failedRefreshRam",
            event="failed refresh ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshRam",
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
            self.failedRefreshRam = self.build_failedRefreshRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRefreshRam.set_target_from_instance(source) == True
        assert self.failedRefreshRam.targetId == 55
        assert self.failedRefreshRam.targetClassUuid == source.uuid
        assert self.failedRefreshRam.targetComponentName == source.componentName
        assert self.failedRefreshRam.targetComponentType == source.componentType
        assert self.failedRefreshRam.targetSystemId == source.systemId
        assert self.failedRefreshRam.targetFolderPath == ""
        assert self.failedRefreshRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedRefreshRam.treat() == True
        assert self.failedRefreshRam.processed == True
        assert self.failedRefreshRam.untreat() == True
        assert self.failedRefreshRam.processed == False

        assert self.failedRefreshRam.lock() == True
        assert self.failedRefreshRam.set_target_from_instance(source) == False
        assert self.failedRefreshRam.update({"targetId": 1}) == False
        assert self.failedRefreshRam.unlock() == True
        assert self.failedRefreshRam.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRefreshRam
        except FailedRefreshRam as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleError):
            raise self.failedRefreshRam
        with self.assertRaises(RamError):
            raise self.failedRefreshRam
        with self.assertRaises(RamEvent):
            raise self.failedRefreshRam
        with self.assertRaises(FailedRefreshSystemStockage):
            raise self.failedRefreshRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise self.failedRefreshRam
        with self.assertRaises(SystemStockageError):
            raise self.failedRefreshRam
        with self.assertRaises(SystemStockageEvent):
            raise self.failedRefreshRam
        with self.assertRaises(FolderLifeCycleError):
            raise self.failedRefreshRam
        with self.assertRaises(FolderError):
            raise self.failedRefreshRam
        with self.assertRaises(FolderEvent):
            raise self.failedRefreshRam
        with self.assertRaises(FailedRefreshSystemComponent):
            raise self.failedRefreshRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedRefreshRam
        with self.assertRaises(SystemComponentError):
            raise self.failedRefreshRam
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRefreshRam
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedRefreshRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedRefreshRam
        with self.assertRaises(ClassError):
            raise self.failedRefreshRam
        with self.assertRaises(ClassEvent):
            raise self.failedRefreshRam
        with self.assertRaises(Error):
            raise self.failedRefreshRam
        with self.assertRaises(Event):
            raise self.failedRefreshRam
        with self.assertRaises(Exception):
            raise self.failedRefreshRam

    def test_scenario_serialization_pipeline(self):
        received = self.failedRefreshRam

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRefreshRam.__init_from_bytes__(received.to_bytes())
                received = FailedRefreshRam.__init_from_json__(received.to_json())

        assert received == self.failedRefreshRam
        assert received.checksum == self.failedRefreshRam.checksum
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

        target = FailedRefreshRam(readOnly=False)
        assert target.from_bytes(self.failedRefreshRam.to_bytes()) == True
        assert target == self.failedRefreshRam

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRefreshRam.to_dict()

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
            alteredFailedRefreshRam = FailedRefreshRam(readOnly=False)
            assert alteredFailedRefreshRam.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRefreshRam.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRefreshRam.clone(readOnly=False)
        assert clone != self.failedRefreshRam

        clone._uuid = self.failedRefreshRam.uuid
        clone._instantiationDatetime = self.failedRefreshRam.instantiationDatetime
        clone._lastModificationDatetime = self.failedRefreshRam.lastModificationDatetime
        assert clone == self.failedRefreshRam
        assert self.failedRefreshRam.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRefreshRam.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRefreshRam(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRefreshRam.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRefreshRam.to_dict()) == True
        assert target.checksum == self.failedRefreshRam.checksum
