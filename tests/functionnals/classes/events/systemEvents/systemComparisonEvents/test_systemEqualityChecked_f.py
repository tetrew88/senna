"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemEqualityChecked import *

class Test_systemEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemEqualityChecked

            attribute:
                systemEqualityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemEqualityChecked(self, readOnly: bool = False):
        return SystemEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemEqualityChecked",
            event="system equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemEqualityChecked",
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
            self.systemEqualityChecked = self.build_systemEqualityChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemEqualityChecked.set_target_from_instance(source) == True
        assert self.systemEqualityChecked.targetId == 55
        assert self.systemEqualityChecked.targetClassUuid == source.uuid
        assert self.systemEqualityChecked.targetSystemName == source.systemName
        assert self.systemEqualityChecked.targetSystemMachine == source.systemMachine
        assert self.systemEqualityChecked.targetSystemComponentCount == 1

        assert self.systemEqualityChecked.treat() == True
        assert self.systemEqualityChecked.processed == True
        assert self.systemEqualityChecked.untreat() == True
        assert self.systemEqualityChecked.processed == False

        assert self.systemEqualityChecked.lock() == True
        assert self.systemEqualityChecked.set_target_from_instance(source) == False
        assert self.systemEqualityChecked.update({"targetId": 1}) == False
        assert self.systemEqualityChecked.unlock() == True
        assert self.systemEqualityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemEqualityChecked
        except SystemEqualityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComparisonEvent):
            raise self.systemEqualityChecked
        with self.assertRaises(SystemEvent):
            raise self.systemEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemEqualityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemEqualityChecked
        with self.assertRaises(Event):
            raise self.systemEqualityChecked
        with self.assertRaises(Exception):
            raise self.systemEqualityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemEqualityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemEqualityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemEqualityChecked.__init_from_json__(received.to_json())

        assert received == self.systemEqualityChecked
        assert received.checksum == self.systemEqualityChecked.checksum
        assert received.isEqual == False
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemEqualityChecked(readOnly=False)
        assert target.from_bytes(self.systemEqualityChecked.to_bytes()) == True
        assert target == self.systemEqualityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemEqualityChecked.to_dict()

        for key, alteredValue in [
            ("isEqual", True),
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemEqualityChecked = SystemEqualityChecked(readOnly=False)
            assert alteredSystemEqualityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemEqualityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemEqualityChecked.clone(readOnly=False)
        assert clone != self.systemEqualityChecked

        clone._uuid = self.systemEqualityChecked.uuid
        clone._instantiationDatetime = self.systemEqualityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemEqualityChecked.lastModificationDatetime
        assert clone == self.systemEqualityChecked
        assert self.systemEqualityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemEqualityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemEqualityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemEqualityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemEqualityChecked.to_dict()) == True
        assert target.checksum == self.systemEqualityChecked.checksum
