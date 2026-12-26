"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessDenied import *

class Test_ramAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the RamAccessDenied

            attribute:
                ramAccessDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramAccessDenied(self, readOnly: bool = False):
        return RamAccessDenied(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="ramAccessDenied",
            event="ram access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessDenied",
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
            self.ramAccessDenied = self.build_ramAccessDenied()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramAccessDenied.set_target_from_instance(source) == True
        assert self.ramAccessDenied.targetId == 55
        assert self.ramAccessDenied.targetClassUuid == source.uuid
        assert self.ramAccessDenied.targetComponentName == source.componentName
        assert self.ramAccessDenied.targetComponentType == source.componentType
        assert self.ramAccessDenied.targetSystemId == source.systemId
        assert self.ramAccessDenied.targetFolderPath == ""
        assert self.ramAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramAccessDenied.treat() == True
        assert self.ramAccessDenied.processed == True
        assert self.ramAccessDenied.untreat() == True
        assert self.ramAccessDenied.processed == False

        assert self.ramAccessDenied.lock() == True
        assert self.ramAccessDenied.set_target_from_instance(source) == False
        assert self.ramAccessDenied.update({"targetId": 1}) == False
        assert self.ramAccessDenied.unlock() == True
        assert self.ramAccessDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramAccessDenied
        except RamAccessDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamAccessError):
            raise self.ramAccessDenied
        with self.assertRaises(RamError):
            raise self.ramAccessDenied
        with self.assertRaises(RamEvent):
            raise self.ramAccessDenied
        with self.assertRaises(SystemStockageAccessDenied):
            raise self.ramAccessDenied
        with self.assertRaises(SystemStockageAccessError):
            raise self.ramAccessDenied
        with self.assertRaises(SystemStockageError):
            raise self.ramAccessDenied
        with self.assertRaises(SystemStockageEvent):
            raise self.ramAccessDenied
        with self.assertRaises(FolderAccessDenied):
            raise self.ramAccessDenied
        with self.assertRaises(FolderAccessError):
            raise self.ramAccessDenied
        with self.assertRaises(FolderError):
            raise self.ramAccessDenied
        with self.assertRaises(FolderEvent):
            raise self.ramAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise self.ramAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise self.ramAccessDenied
        with self.assertRaises(SystemComponentError):
            raise self.ramAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.ramAccessDenied
        with self.assertRaises(ClassAccessError):
            raise self.ramAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise self.ramAccessDenied
        with self.assertRaises(ClassError):
            raise self.ramAccessDenied
        with self.assertRaises(ClassEvent):
            raise self.ramAccessDenied
        with self.assertRaises(Error):
            raise self.ramAccessDenied
        with self.assertRaises(Event):
            raise self.ramAccessDenied
        with self.assertRaises(Exception):
            raise self.ramAccessDenied

    def test_scenario_serialization_pipeline(self):
        received = self.ramAccessDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamAccessDenied.__init_from_bytes__(received.to_bytes())
                received = RamAccessDenied.__init_from_json__(received.to_json())

        assert received == self.ramAccessDenied
        assert received.checksum == self.ramAccessDenied.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = RamAccessDenied(readOnly=False)
        assert target.from_bytes(self.ramAccessDenied.to_bytes()) == True
        assert target == self.ramAccessDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramAccessDenied.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredRamAccessDenied = RamAccessDenied(readOnly=False)
            assert alteredRamAccessDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamAccessDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramAccessDenied.clone(readOnly=False)
        assert clone != self.ramAccessDenied

        clone._uuid = self.ramAccessDenied.uuid
        clone._instantiationDatetime = self.ramAccessDenied.instantiationDatetime
        clone._lastModificationDatetime = self.ramAccessDenied.lastModificationDatetime
        assert clone == self.ramAccessDenied
        assert self.ramAccessDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.ramAccessDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamAccessDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramAccessDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramAccessDenied.to_dict()) == True
        assert target.checksum == self.ramAccessDenied.checksum
