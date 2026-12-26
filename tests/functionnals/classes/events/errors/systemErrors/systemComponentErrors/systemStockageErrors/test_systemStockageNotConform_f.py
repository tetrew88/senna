"""extra import"""
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageNotConform import *

class Test_systemStockageNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemStockageNotConform

            attribute:
                systemStockageNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStockageNotConform(self, readOnly: bool = False):
        return SystemStockageNotConform(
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
            eventType="systemStockageNotConform",
            event="system stockage not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageNotConform",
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
            self.systemStockageNotConform = self.build_systemStockageNotConform()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStockageNotConform.set_target_from_instance(source) == True
        assert self.systemStockageNotConform.targetId == 55
        assert self.systemStockageNotConform.targetClassUuid == source.uuid
        assert self.systemStockageNotConform.targetComponentName == source.componentName
        assert self.systemStockageNotConform.targetComponentType == source.componentType
        assert self.systemStockageNotConform.targetSystemId == source.systemId
        assert self.systemStockageNotConform.targetFolderPath == source.folderPath
        assert self.systemStockageNotConform.targetFolderName == source.folderName
        assert self.systemStockageNotConform.targetFolderSize == source.folderSize
        assert self.systemStockageNotConform.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.systemStockageNotConform.treat() == True
        assert self.systemStockageNotConform.processed == True
        assert self.systemStockageNotConform.untreat() == True
        assert self.systemStockageNotConform.processed == False

        assert self.systemStockageNotConform.lock() == True
        assert self.systemStockageNotConform.set_target_from_instance(source) == False
        assert self.systemStockageNotConform.update({"targetId": 1}) == False
        assert self.systemStockageNotConform.unlock() == True
        assert self.systemStockageNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStockageNotConform
        except SystemStockageNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemStockageError):
            raise self.systemStockageNotConform
        with self.assertRaises(SystemStockageEvent):
            raise self.systemStockageNotConform
        with self.assertRaises(FolderNotConform):
            raise self.systemStockageNotConform
        with self.assertRaises(FolderError):
            raise self.systemStockageNotConform
        with self.assertRaises(FolderEvent):
            raise self.systemStockageNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise self.systemStockageNotConform
        with self.assertRaises(SystemComponentError):
            raise self.systemStockageNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.systemStockageNotConform
        with self.assertRaises(ClassNotConform):
            raise self.systemStockageNotConform
        with self.assertRaises(ClassError):
            raise self.systemStockageNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemStockageNotConform
        with self.assertRaises(Error):
            raise self.systemStockageNotConform
        with self.assertRaises(Event):
            raise self.systemStockageNotConform
        with self.assertRaises(Exception):
            raise self.systemStockageNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemStockageNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStockageNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemStockageNotConform.__init_from_json__(received.to_json())

        assert received == self.systemStockageNotConform
        assert received.checksum == self.systemStockageNotConform.checksum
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

        target = SystemStockageNotConform(readOnly=False)
        assert target.from_bytes(self.systemStockageNotConform.to_bytes()) == True
        assert target == self.systemStockageNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStockageNotConform.to_dict()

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
            alteredSystemStockageNotConform = SystemStockageNotConform(readOnly=False)
            assert alteredSystemStockageNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStockageNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStockageNotConform.clone(readOnly=False)
        assert clone != self.systemStockageNotConform

        clone._uuid = self.systemStockageNotConform.uuid
        clone._instantiationDatetime = self.systemStockageNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemStockageNotConform.lastModificationDatetime
        assert clone == self.systemStockageNotConform
        assert self.systemStockageNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStockageNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStockageNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStockageNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStockageNotConform.to_dict()) == True
        assert target.checksum == self.systemStockageNotConform.checksum
