"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.systemComponentComparisonError import *

class Test_systemComponentComparisonError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentComparisonError

            attribute:
                systemComponentComparisonError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentComparisonError(self, readOnly: bool = False):
        return SystemComponentComparisonError(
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
            eventType="systemComponentComparisonError",
            event="system component comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentComparisonError",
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
            self.systemComponentComparisonError = self.build_systemComponentComparisonError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentComparisonError.set_target_from_instance(source) == True
        assert self.systemComponentComparisonError.targetId == 55
        assert self.systemComponentComparisonError.targetClassUuid == source.uuid
        assert self.systemComponentComparisonError.targetComponentName == source.componentName
        assert self.systemComponentComparisonError.targetComponentType == source.componentType
        assert self.systemComponentComparisonError.targetSystemId == source.systemId

        assert self.systemComponentComparisonError.treat() == True
        assert self.systemComponentComparisonError.processed == True
        assert self.systemComponentComparisonError.untreat() == True
        assert self.systemComponentComparisonError.processed == False

        assert self.systemComponentComparisonError.lock() == True
        assert self.systemComponentComparisonError.set_target_from_instance(source) == False
        assert self.systemComponentComparisonError.update({"targetId": 1}) == False
        assert self.systemComponentComparisonError.unlock() == True
        assert self.systemComponentComparisonError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentComparisonError
        except SystemComponentComparisonError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentComparisonError
        with self.assertRaises(ClassComparisonError):
            raise self.systemComponentComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise self.systemComponentComparisonError
        with self.assertRaises(ClassError):
            raise self.systemComponentComparisonError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentComparisonError
        with self.assertRaises(Error):
            raise self.systemComponentComparisonError
        with self.assertRaises(Event):
            raise self.systemComponentComparisonError
        with self.assertRaises(Exception):
            raise self.systemComponentComparisonError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentComparisonError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentComparisonError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentComparisonError.__init_from_json__(received.to_json())

        assert received == self.systemComponentComparisonError
        assert received.checksum == self.systemComponentComparisonError.checksum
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

        target = SystemComponentComparisonError(readOnly=False)
        assert target.from_bytes(self.systemComponentComparisonError.to_bytes()) == True
        assert target == self.systemComponentComparisonError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentComparisonError.to_dict()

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
            alteredSystemComponentComparisonError = SystemComponentComparisonError(readOnly=False)
            assert alteredSystemComponentComparisonError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentComparisonError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentComparisonError.clone(readOnly=False)
        assert clone != self.systemComponentComparisonError

        clone._uuid = self.systemComponentComparisonError.uuid
        clone._instantiationDatetime = self.systemComponentComparisonError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentComparisonError.lastModificationDatetime
        assert clone == self.systemComponentComparisonError
        assert self.systemComponentComparisonError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentComparisonError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentComparisonError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentComparisonError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentComparisonError.to_dict()) == True
        assert target.checksum == self.systemComponentComparisonError.checksum
