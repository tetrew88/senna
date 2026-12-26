"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *

class Test_failedCheckSystemComponentEquality_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentEquality

            attribute:
                failedCheckSystemComponentEquality: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemComponentEquality(self, readOnly: bool = False):
        return FailedCheckSystemComponentEquality(
            id=1,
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
            eventType="failedCheckSystemComponentEquality",
            event="failed check system component equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentEquality",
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
            self.failedCheckSystemComponentEquality = self.build_failedCheckSystemComponentEquality()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentEquality.targetId == 55
        assert self.failedCheckSystemComponentEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentEquality.targetSystemId == source.systemId

        assert self.failedCheckSystemComponentEquality.treat() == True
        assert self.failedCheckSystemComponentEquality.processed == True
        assert self.failedCheckSystemComponentEquality.untreat() == True
        assert self.failedCheckSystemComponentEquality.processed == False

        assert self.failedCheckSystemComponentEquality.lock() == True
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(source) == False
        assert self.failedCheckSystemComponentEquality.update({"targetId": 1}) == False
        assert self.failedCheckSystemComponentEquality.unlock() == True
        assert self.failedCheckSystemComponentEquality.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemComponentEquality
        except FailedCheckSystemComponentEquality as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentComparisonError):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(ClassComparisonError):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(ClassComparisonEvent):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(Error):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(Event):
            raise self.failedCheckSystemComponentEquality
        with self.assertRaises(Exception):
            raise self.failedCheckSystemComponentEquality

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemComponentEquality

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemComponentEquality.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemComponentEquality.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemComponentEquality
        assert received.checksum == self.failedCheckSystemComponentEquality.checksum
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

        target = FailedCheckSystemComponentEquality(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemComponentEquality.to_bytes()) == True
        assert target == self.failedCheckSystemComponentEquality

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemComponentEquality.to_dict()

        for key, alteredValue in [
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
            alteredFailedCheckSystemComponentEquality = FailedCheckSystemComponentEquality(readOnly=False)
            assert alteredFailedCheckSystemComponentEquality.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemComponentEquality.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemComponentEquality.clone(readOnly=False)
        assert clone != self.failedCheckSystemComponentEquality

        clone._uuid = self.failedCheckSystemComponentEquality.uuid
        clone._instantiationDatetime = self.failedCheckSystemComponentEquality.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemComponentEquality.lastModificationDatetime
        assert clone == self.failedCheckSystemComponentEquality
        assert self.failedCheckSystemComponentEquality.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemComponentEquality.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemComponentEquality(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemComponentEquality.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemComponentEquality.to_dict()) == True
        assert target.checksum == self.failedCheckSystemComponentEquality.checksum
