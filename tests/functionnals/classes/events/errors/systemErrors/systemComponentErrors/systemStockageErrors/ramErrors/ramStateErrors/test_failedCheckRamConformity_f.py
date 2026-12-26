"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedCheckRamConformity import *

class Test_failedCheckRamConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckRamConformity

            attribute:
                failedCheckRamConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckRamConformity(self, readOnly: bool = False):
        return FailedCheckRamConformity(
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
            eventType="failedCheckRamConformity",
            event="failed check ram conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamConformity",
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
            self.failedCheckRamConformity = self.build_failedCheckRamConformity()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckRamConformity.set_target_from_instance(source) == True
        assert self.failedCheckRamConformity.targetId == 55
        assert self.failedCheckRamConformity.targetClassUuid == source.uuid
        assert self.failedCheckRamConformity.targetComponentName == source.componentName
        assert self.failedCheckRamConformity.targetComponentType == source.componentType
        assert self.failedCheckRamConformity.targetSystemId == source.systemId
        assert self.failedCheckRamConformity.targetFolderPath == ""
        assert self.failedCheckRamConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.failedCheckRamConformity.treat() == True
        assert self.failedCheckRamConformity.processed == True
        assert self.failedCheckRamConformity.untreat() == True
        assert self.failedCheckRamConformity.processed == False

        assert self.failedCheckRamConformity.lock() == True
        assert self.failedCheckRamConformity.set_target_from_instance(source) == False
        assert self.failedCheckRamConformity.update({"targetId": 1}) == False
        assert self.failedCheckRamConformity.unlock() == True
        assert self.failedCheckRamConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckRamConformity
        except FailedCheckRamConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamStateError):
            raise self.failedCheckRamConformity
        with self.assertRaises(RamError):
            raise self.failedCheckRamConformity
        with self.assertRaises(RamEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(FailedCheckSystemStockageConformity):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemStockageStateError):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemStockageError):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemStockageEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(FailedCheckFolderConformity):
            raise self.failedCheckRamConformity
        with self.assertRaises(FolderStateError):
            raise self.failedCheckRamConformity
        with self.assertRaises(FolderError):
            raise self.failedCheckRamConformity
        with self.assertRaises(FolderEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemComponentStateError):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckRamConformity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckRamConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckRamConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckRamConformity
        with self.assertRaises(Error):
            raise self.failedCheckRamConformity
        with self.assertRaises(Event):
            raise self.failedCheckRamConformity
        with self.assertRaises(Exception):
            raise self.failedCheckRamConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckRamConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckRamConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckRamConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckRamConformity
        assert received.checksum == self.failedCheckRamConformity.checksum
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

        target = FailedCheckRamConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckRamConformity.to_bytes()) == True
        assert target == self.failedCheckRamConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckRamConformity.to_dict()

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
            alteredFailedCheckRamConformity = FailedCheckRamConformity(readOnly=False)
            assert alteredFailedCheckRamConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckRamConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckRamConformity.clone(readOnly=False)
        assert clone != self.failedCheckRamConformity

        clone._uuid = self.failedCheckRamConformity.uuid
        clone._instantiationDatetime = self.failedCheckRamConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckRamConformity.lastModificationDatetime
        assert clone == self.failedCheckRamConformity
        assert self.failedCheckRamConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckRamConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckRamConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckRamConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckRamConformity.to_dict()) == True
        assert target.checksum == self.failedCheckRamConformity.checksum
