"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAttributeNotConform import *

class Test_ramAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the RamAttributeNotConform

            attribute:
                ramAttributeNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramAttributeNotConform(self, readOnly: bool = False):
        return RamAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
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
            eventType="ramAttributeNotConform",
            event="ram attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAttributeNotConform",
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
            self.ramAttributeNotConform = self.build_ramAttributeNotConform()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramAttributeNotConform.set_target_from_instance(source) == True
        assert self.ramAttributeNotConform.targetId == 55
        assert self.ramAttributeNotConform.targetClassUuid == source.uuid
        assert self.ramAttributeNotConform.targetComponentName == source.componentName
        assert self.ramAttributeNotConform.targetComponentType == source.componentType
        assert self.ramAttributeNotConform.targetSystemId == source.systemId
        assert self.ramAttributeNotConform.targetFolderPath == ""
        assert self.ramAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramAttributeNotConform.treat() == True
        assert self.ramAttributeNotConform.processed == True
        assert self.ramAttributeNotConform.untreat() == True
        assert self.ramAttributeNotConform.processed == False

        assert self.ramAttributeNotConform.lock() == True
        assert self.ramAttributeNotConform.set_target_from_instance(source) == False
        assert self.ramAttributeNotConform.update({"targetId": 1}) == False
        assert self.ramAttributeNotConform.unlock() == True
        assert self.ramAttributeNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramAttributeNotConform
        except RamAttributeNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamError):
            raise self.ramAttributeNotConform
        with self.assertRaises(RamEvent):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemStockageAttributeNotConform):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemStockageError):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemStockageEvent):
            raise self.ramAttributeNotConform
        with self.assertRaises(FolderAttributeNotConform):
            raise self.ramAttributeNotConform
        with self.assertRaises(FolderError):
            raise self.ramAttributeNotConform
        with self.assertRaises(FolderEvent):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise self.ramAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.ramAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise self.ramAttributeNotConform
        with self.assertRaises(ClassError):
            raise self.ramAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise self.ramAttributeNotConform
        with self.assertRaises(Error):
            raise self.ramAttributeNotConform
        with self.assertRaises(Event):
            raise self.ramAttributeNotConform
        with self.assertRaises(Exception):
            raise self.ramAttributeNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.ramAttributeNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamAttributeNotConform.__init_from_bytes__(received.to_bytes())
                received = RamAttributeNotConform.__init_from_json__(received.to_json())

        assert received == self.ramAttributeNotConform
        assert received.checksum == self.ramAttributeNotConform.checksum
        assert received.attributeName == "description"
        assert received.expectedType == "str"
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

        target = RamAttributeNotConform(readOnly=False)
        assert target.from_bytes(self.ramAttributeNotConform.to_bytes()) == True
        assert target == self.ramAttributeNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramAttributeNotConform.to_dict()

        for key, alteredValue in [
            ("attributeName", "tags"),
            ("expectedType", "list"),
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
            alteredRamAttributeNotConform = RamAttributeNotConform(readOnly=False)
            assert alteredRamAttributeNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamAttributeNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramAttributeNotConform.clone(readOnly=False)
        assert clone != self.ramAttributeNotConform

        clone._uuid = self.ramAttributeNotConform.uuid
        clone._instantiationDatetime = self.ramAttributeNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.ramAttributeNotConform.lastModificationDatetime
        assert clone == self.ramAttributeNotConform
        assert self.ramAttributeNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.ramAttributeNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamAttributeNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramAttributeNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramAttributeNotConform.to_dict()) == True
        assert target.checksum == self.ramAttributeNotConform.checksum
