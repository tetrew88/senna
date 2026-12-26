"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramNotConform import *

class Test_ramNotConform_f(unittest.TestCase):
    """
        functional testing class of the RamNotConform

            attribute:
                ramNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramNotConform(self, readOnly: bool = False):
        return RamNotConform(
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
            eventType="ramNotConform",
            event="ram not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamNotConform",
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
            self.ramNotConform = self.build_ramNotConform()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramNotConform.set_target_from_instance(source) == True
        assert self.ramNotConform.targetId == 55
        assert self.ramNotConform.targetClassUuid == source.uuid
        assert self.ramNotConform.targetComponentName == source.componentName
        assert self.ramNotConform.targetComponentType == source.componentType
        assert self.ramNotConform.targetSystemId == source.systemId
        assert self.ramNotConform.targetFolderPath == ""
        assert self.ramNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramNotConform.treat() == True
        assert self.ramNotConform.processed == True
        assert self.ramNotConform.untreat() == True
        assert self.ramNotConform.processed == False

        assert self.ramNotConform.lock() == True
        assert self.ramNotConform.set_target_from_instance(source) == False
        assert self.ramNotConform.update({"targetId": 1}) == False
        assert self.ramNotConform.unlock() == True
        assert self.ramNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramNotConform
        except RamNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramNotConform
        with self.assertRaises(RamEvent):
            raise self.ramNotConform
        with self.assertRaises(SystemStockageNotConform):
            raise self.ramNotConform
        with self.assertRaises(SystemStockageError):
            raise self.ramNotConform
        with self.assertRaises(SystemStockageEvent):
            raise self.ramNotConform
        with self.assertRaises(FolderNotConform):
            raise self.ramNotConform
        with self.assertRaises(FolderError):
            raise self.ramNotConform
        with self.assertRaises(FolderEvent):
            raise self.ramNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise self.ramNotConform
        with self.assertRaises(SystemComponentError):
            raise self.ramNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.ramNotConform
        with self.assertRaises(ClassNotConform):
            raise self.ramNotConform
        with self.assertRaises(ClassError):
            raise self.ramNotConform
        with self.assertRaises(ClassEvent):
            raise self.ramNotConform
        with self.assertRaises(Error):
            raise self.ramNotConform
        with self.assertRaises(Event):
            raise self.ramNotConform
        with self.assertRaises(Exception):
            raise self.ramNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.ramNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamNotConform.__init_from_bytes__(received.to_bytes())
                received = RamNotConform.__init_from_json__(received.to_json())

        assert received == self.ramNotConform
        assert received.checksum == self.ramNotConform.checksum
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

        target = RamNotConform(readOnly=False)
        assert target.from_bytes(self.ramNotConform.to_bytes()) == True
        assert target == self.ramNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramNotConform.to_dict()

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
            alteredRamNotConform = RamNotConform(readOnly=False)
            assert alteredRamNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramNotConform.clone(readOnly=False)
        assert clone != self.ramNotConform

        clone._uuid = self.ramNotConform.uuid
        clone._instantiationDatetime = self.ramNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.ramNotConform.lastModificationDatetime
        assert clone == self.ramNotConform
        assert self.ramNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.ramNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramNotConform.to_dict()) == True
        assert target.checksum == self.ramNotConform.checksum
