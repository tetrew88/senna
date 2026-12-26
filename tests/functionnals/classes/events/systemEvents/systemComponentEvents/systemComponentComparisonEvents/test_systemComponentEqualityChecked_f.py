"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *

class Test_systemComponentEqualityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentEqualityChecked

            attribute:
                systemComponentEqualityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentEqualityChecked(self, readOnly: bool = False):
        return SystemComponentEqualityChecked(
            id=1,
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
            eventType="systemComponentEqualityChecked",
            event="system component equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentEqualityChecked",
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
            self.systemComponentEqualityChecked = self.build_systemComponentEqualityChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentEqualityChecked.set_target_from_instance(source) == True
        assert self.systemComponentEqualityChecked.targetId == 55
        assert self.systemComponentEqualityChecked.targetClassUuid == source.uuid
        assert self.systemComponentEqualityChecked.targetComponentName == source.componentName
        assert self.systemComponentEqualityChecked.targetComponentType == source.componentType
        assert self.systemComponentEqualityChecked.targetSystemId == source.systemId

        assert self.systemComponentEqualityChecked.treat() == True
        assert self.systemComponentEqualityChecked.processed == True
        assert self.systemComponentEqualityChecked.untreat() == True
        assert self.systemComponentEqualityChecked.processed == False

        assert self.systemComponentEqualityChecked.lock() == True
        assert self.systemComponentEqualityChecked.set_target_from_instance(source) == False
        assert self.systemComponentEqualityChecked.update({"targetId": 1}) == False
        assert self.systemComponentEqualityChecked.unlock() == True
        assert self.systemComponentEqualityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentEqualityChecked
        except SystemComponentEqualityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.systemComponentEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemComponentEqualityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemComponentEqualityChecked
        with self.assertRaises(Event):
            raise self.systemComponentEqualityChecked
        with self.assertRaises(Exception):
            raise self.systemComponentEqualityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentEqualityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentEqualityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemComponentEqualityChecked.__init_from_json__(received.to_json())

        assert received == self.systemComponentEqualityChecked
        assert received.checksum == self.systemComponentEqualityChecked.checksum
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

        target = SystemComponentEqualityChecked(readOnly=False)
        assert target.from_bytes(self.systemComponentEqualityChecked.to_bytes()) == True
        assert target == self.systemComponentEqualityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentEqualityChecked.to_dict()

        for key, alteredValue in [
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
            alteredSystemComponentEqualityChecked = SystemComponentEqualityChecked(readOnly=False)
            assert alteredSystemComponentEqualityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentEqualityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentEqualityChecked.clone(readOnly=False)
        assert clone != self.systemComponentEqualityChecked

        clone._uuid = self.systemComponentEqualityChecked.uuid
        clone._instantiationDatetime = self.systemComponentEqualityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentEqualityChecked.lastModificationDatetime
        assert clone == self.systemComponentEqualityChecked
        assert self.systemComponentEqualityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentEqualityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentEqualityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentEqualityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentEqualityChecked.to_dict()) == True
        assert target.checksum == self.systemComponentEqualityChecked.checksum
