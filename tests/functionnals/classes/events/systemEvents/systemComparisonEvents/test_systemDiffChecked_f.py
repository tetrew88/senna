"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemDiffChecked import *

class Test_systemDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemDiffChecked

            attribute:
                systemDiffChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemDiffChecked(self, readOnly: bool = False):
        return SystemDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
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
            eventType="systemDiffChecked",
            event="system diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDiffChecked",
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
            self.systemDiffChecked = self.build_systemDiffChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemDiffChecked.set_target_from_instance(source) == True
        assert self.systemDiffChecked.targetId == 55
        assert self.systemDiffChecked.targetClassUuid == source.uuid
        assert self.systemDiffChecked.targetSystemName == source.systemName
        assert self.systemDiffChecked.targetSystemMachine == source.systemMachine
        assert self.systemDiffChecked.targetSystemComponentCount == 1

        assert self.systemDiffChecked.treat() == True
        assert self.systemDiffChecked.processed == True
        assert self.systemDiffChecked.untreat() == True
        assert self.systemDiffChecked.processed == False

        assert self.systemDiffChecked.lock() == True
        assert self.systemDiffChecked.set_target_from_instance(source) == False
        assert self.systemDiffChecked.update({"targetId": 1}) == False
        assert self.systemDiffChecked.unlock() == True
        assert self.systemDiffChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemDiffChecked
        except SystemDiffChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComparisonEvent):
            raise self.systemDiffChecked
        with self.assertRaises(SystemEvent):
            raise self.systemDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemDiffChecked
        with self.assertRaises(ClassEvent):
            raise self.systemDiffChecked
        with self.assertRaises(Event):
            raise self.systemDiffChecked
        with self.assertRaises(Exception):
            raise self.systemDiffChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemDiffChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemDiffChecked.__init_from_bytes__(received.to_bytes())
                received = SystemDiffChecked.__init_from_json__(received.to_json())

        assert received == self.systemDiffChecked
        assert received.checksum == self.systemDiffChecked.checksum
        assert received.differences == {"description": {"old": "a", "new": "b"}}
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

        target = SystemDiffChecked(readOnly=False)
        assert target.from_bytes(self.systemDiffChecked.to_bytes()) == True
        assert target == self.systemDiffChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemDiffChecked.to_dict()

        for key, alteredValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}),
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
            alteredSystemDiffChecked = SystemDiffChecked(readOnly=False)
            assert alteredSystemDiffChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemDiffChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemDiffChecked.clone(readOnly=False)
        assert clone != self.systemDiffChecked

        clone._uuid = self.systemDiffChecked.uuid
        clone._instantiationDatetime = self.systemDiffChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemDiffChecked.lastModificationDatetime
        assert clone == self.systemDiffChecked
        assert self.systemDiffChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemDiffChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemDiffChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemDiffChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemDiffChecked.to_dict()) == True
        assert target.checksum == self.systemDiffChecked.checksum
