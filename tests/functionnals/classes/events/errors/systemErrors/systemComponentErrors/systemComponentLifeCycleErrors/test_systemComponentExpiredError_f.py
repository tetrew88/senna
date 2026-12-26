"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentExpiredError import *

class Test_systemComponentExpiredError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentExpiredError

            attribute:
                systemComponentExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentExpiredError(self, readOnly: bool = False):
        return SystemComponentExpiredError(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentExpiredError",
            event="system component expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExpiredError",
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
            self.systemComponentExpiredError = self.build_systemComponentExpiredError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentExpiredError.set_target_from_instance(source) == True
        assert self.systemComponentExpiredError.targetId == 55
        assert self.systemComponentExpiredError.targetClassUuid == source.uuid
        assert self.systemComponentExpiredError.targetComponentName == source.componentName
        assert self.systemComponentExpiredError.targetComponentType == source.componentType
        assert self.systemComponentExpiredError.targetSystemId == source.systemId

        assert self.systemComponentExpiredError.treat() == True
        assert self.systemComponentExpiredError.processed == True
        assert self.systemComponentExpiredError.untreat() == True
        assert self.systemComponentExpiredError.processed == False

        assert self.systemComponentExpiredError.lock() == True
        assert self.systemComponentExpiredError.set_target_from_instance(source) == False
        assert self.systemComponentExpiredError.update({"targetId": 1}) == False
        assert self.systemComponentExpiredError.unlock() == True
        assert self.systemComponentExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentExpiredError
        except SystemComponentExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.systemComponentExpiredError
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.systemComponentExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentExpiredError
        with self.assertRaises(ClassError):
            raise self.systemComponentExpiredError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentExpiredError
        with self.assertRaises(Error):
            raise self.systemComponentExpiredError
        with self.assertRaises(Event):
            raise self.systemComponentExpiredError
        with self.assertRaises(Exception):
            raise self.systemComponentExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentExpiredError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentExpiredError.__init_from_json__(received.to_json())

        assert received == self.systemComponentExpiredError
        assert received.checksum == self.systemComponentExpiredError.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentExpiredError(readOnly=False)
        assert target.from_bytes(self.systemComponentExpiredError.to_bytes()) == True
        assert target == self.systemComponentExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentExpiredError.to_dict()

        for key, alteredValue in [
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentExpiredError = SystemComponentExpiredError(readOnly=False)
            assert alteredSystemComponentExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentExpiredError.clone(readOnly=False)
        assert clone != self.systemComponentExpiredError

        clone._uuid = self.systemComponentExpiredError.uuid
        clone._instantiationDatetime = self.systemComponentExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentExpiredError.lastModificationDatetime
        assert clone == self.systemComponentExpiredError
        assert self.systemComponentExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentExpiredError.to_dict()) == True
        assert target.checksum == self.systemComponentExpiredError.checksum
