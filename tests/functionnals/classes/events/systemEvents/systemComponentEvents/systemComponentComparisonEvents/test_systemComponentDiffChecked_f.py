"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentDiffChecked import *

class Test_systemComponentDiffChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentDiffChecked

            attribute:
                systemComponentDiffChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentDiffChecked(self, readOnly: bool = False):
        return SystemComponentDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentDiffChecked",
            event="system component diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDiffChecked",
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
            self.systemComponentDiffChecked = self.build_systemComponentDiffChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentDiffChecked.set_target_from_instance(source) == True
        assert self.systemComponentDiffChecked.targetId == 55
        assert self.systemComponentDiffChecked.targetClassUuid == source.uuid
        assert self.systemComponentDiffChecked.targetComponentName == source.componentName
        assert self.systemComponentDiffChecked.targetComponentType == source.componentType
        assert self.systemComponentDiffChecked.targetSystemId == source.systemId

        assert self.systemComponentDiffChecked.treat() == True
        assert self.systemComponentDiffChecked.processed == True
        assert self.systemComponentDiffChecked.untreat() == True
        assert self.systemComponentDiffChecked.processed == False

        assert self.systemComponentDiffChecked.lock() == True
        assert self.systemComponentDiffChecked.set_target_from_instance(source) == False
        assert self.systemComponentDiffChecked.update({"targetId": 1}) == False
        assert self.systemComponentDiffChecked.unlock() == True
        assert self.systemComponentDiffChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentDiffChecked
        except SystemComponentDiffChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.systemComponentDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemComponentDiffChecked
        with self.assertRaises(ClassEvent):
            raise self.systemComponentDiffChecked
        with self.assertRaises(Event):
            raise self.systemComponentDiffChecked
        with self.assertRaises(Exception):
            raise self.systemComponentDiffChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentDiffChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentDiffChecked.__init_from_bytes__(received.to_bytes())
                received = SystemComponentDiffChecked.__init_from_json__(received.to_json())

        assert received == self.systemComponentDiffChecked
        assert received.checksum == self.systemComponentDiffChecked.checksum
        assert received.differences == {"description": {"old": "a", "new": "b"}}
        assert received.isEqual == False
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentDiffChecked(readOnly=False)
        assert target.from_bytes(self.systemComponentDiffChecked.to_bytes()) == True
        assert target == self.systemComponentDiffChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentDiffChecked.to_dict()

        for key, alteredValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}),
            ("isEqual", True),
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentDiffChecked = SystemComponentDiffChecked(readOnly=False)
            assert alteredSystemComponentDiffChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentDiffChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentDiffChecked.clone(readOnly=False)
        assert clone != self.systemComponentDiffChecked

        clone._uuid = self.systemComponentDiffChecked.uuid
        clone._instantiationDatetime = self.systemComponentDiffChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentDiffChecked.lastModificationDatetime
        assert clone == self.systemComponentDiffChecked
        assert self.systemComponentDiffChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentDiffChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentDiffChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentDiffChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentDiffChecked.to_dict()) == True
        assert target.checksum == self.systemComponentDiffChecked.checksum
