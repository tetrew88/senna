"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramExpired import *

class Test_ramExpired_f(unittest.TestCase):
    """
        functional testing class of the RamExpired

            attribute:
                ramExpired: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_ramExpired(self, readOnly: bool = False):
        return RamExpired(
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
            eventType="ramExpired",
            event="ram expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamExpired",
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
            self.ramExpired = self.build_ramExpired()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.ramExpired.set_target_from_instance(source) == True
        assert self.ramExpired.targetId == 55
        assert self.ramExpired.targetClassUuid == source.uuid
        assert self.ramExpired.targetComponentName == source.componentName
        assert self.ramExpired.targetComponentType == source.componentType
        assert self.ramExpired.targetSystemId == source.systemId
        assert self.ramExpired.targetFolderPath == ""
        assert self.ramExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        assert self.ramExpired.treat() == True
        assert self.ramExpired.processed == True
        assert self.ramExpired.untreat() == True
        assert self.ramExpired.processed == False

        assert self.ramExpired.lock() == True
        assert self.ramExpired.set_target_from_instance(source) == False
        assert self.ramExpired.update({"targetId": 1}) == False
        assert self.ramExpired.unlock() == True
        assert self.ramExpired.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.ramExpired
        except RamExpired as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(RamLifeCycleEvent):
            raise self.ramExpired
        with self.assertRaises(RamEvent):
            raise self.ramExpired
        with self.assertRaises(SystemStockageExpired):
            raise self.ramExpired
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise self.ramExpired
        with self.assertRaises(SystemStockageEvent):
            raise self.ramExpired
        with self.assertRaises(FolderExpired):
            raise self.ramExpired
        with self.assertRaises(FolderLifeCycleEvent):
            raise self.ramExpired
        with self.assertRaises(FolderEvent):
            raise self.ramExpired
        with self.assertRaises(SystemComponentExpired):
            raise self.ramExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.ramExpired
        with self.assertRaises(SystemComponentEvent):
            raise self.ramExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.ramExpired
        with self.assertRaises(ClassEvent):
            raise self.ramExpired
        with self.assertRaises(Event):
            raise self.ramExpired
        with self.assertRaises(Exception):
            raise self.ramExpired

    def test_scenario_serialization_pipeline(self):
        received = self.ramExpired

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = RamExpired.__init_from_bytes__(received.to_bytes())
                received = RamExpired.__init_from_json__(received.to_json())

        assert received == self.ramExpired
        assert received.checksum == self.ramExpired.checksum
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

        target = RamExpired(readOnly=False)
        assert target.from_bytes(self.ramExpired.to_bytes()) == True
        assert target == self.ramExpired

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.ramExpired.to_dict()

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
            alteredRamExpired = RamExpired(readOnly=False)
            assert alteredRamExpired.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredRamExpired.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.ramExpired.clone(readOnly=False)
        assert clone != self.ramExpired

        clone._uuid = self.ramExpired.uuid
        clone._instantiationDatetime = self.ramExpired.instantiationDatetime
        clone._lastModificationDatetime = self.ramExpired.lastModificationDatetime
        assert clone == self.ramExpired
        assert self.ramExpired.diff(clone) == {}

        clone.targetId = 88
        assert self.ramExpired.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = RamExpired(readOnly=False)
        checksum = target.checksum
        corrupted = self.ramExpired.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.ramExpired.to_dict()) == True
        assert target.checksum == self.ramExpired.checksum
