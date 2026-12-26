"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAttributeNotConform import *

class Test_systemStockageAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageAttributeNotConform

            attribute:
                systemStockageAttributeNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageAttributeNotConform(self, readOnly: bool = False):
        return SystemStockageAttributeNotConform(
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
            eventType="systemStockageAttributeNotConform",
            event="system stockage attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageAttributeNotConform",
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
            self.systemStockageAttributeNotConform = self.build_systemStockageAttributeNotConform()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemStockageAttributeNotConform.targetId == 55
        assert self.systemStockageAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemStockageAttributeNotConform.targetComponentName == source.componentName
        assert self.systemStockageAttributeNotConform.targetComponentType == source.componentType
        assert self.systemStockageAttributeNotConform.targetSystemId == source.systemId
        assert self.systemStockageAttributeNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageAttributeNotConform.targetFolderName == source.folderName
        assert self.systemStockageAttributeNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageAttributeNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageAttributeNotConform.treat() == True
        assert self.systemStockageAttributeNotConform.processed == True
        assert self.systemStockageAttributeNotConform.untreat() == True
        assert self.systemStockageAttributeNotConform.processed == False

        assert self.systemStockageAttributeNotConform.lock() == True
        assert self.systemStockageAttributeNotConform.set_target_from_instance(source) == False
        assert self.systemStockageAttributeNotConform.update({"targetId": 1}) == False
        assert self.systemStockageAttributeNotConform.unlock() == True
        assert self.systemStockageAttributeNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageAttributeNotConform
        except SystemStockageAttributeNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(FolderAttributeNotConform):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(FolderError):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(FolderEvent):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(ClassError):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(Error):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(Event):
            raise self.systemStockageAttributeNotConform
        with self.assertRaises(Exception):
            raise self.systemStockageAttributeNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageAttributeNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageAttributeNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemStockageAttributeNotConform.__init_from_json__(received.to_json())

        assert received == self.systemStockageAttributeNotConform
        assert received.checksum == self.systemStockageAttributeNotConform.checksum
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

        target = SystemStockageAttributeNotConform(readOnly=False)
        assert target.from_bytes(self.systemStockageAttributeNotConform.to_bytes()) == True
        assert target == self.systemStockageAttributeNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageAttributeNotConform.to_dict()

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
            alteredSystemStockageAttributeNotConform = SystemStockageAttributeNotConform(readOnly=False)
            assert alteredSystemStockageAttributeNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageAttributeNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageAttributeNotConform.clone(readOnly=False)
        assert clone != self.systemStockageAttributeNotConform

        clone._uuid = self.systemStockageAttributeNotConform.uuid
        clone._instantiationDatetime = self.systemStockageAttributeNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageAttributeNotConform.lastModificationDatetime
        assert clone == self.systemStockageAttributeNotConform
        assert self.systemStockageAttributeNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageAttributeNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageAttributeNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageAttributeNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageAttributeNotConform.to_dict()) == True
        assert target.checksum == self.systemStockageAttributeNotConform.checksum
