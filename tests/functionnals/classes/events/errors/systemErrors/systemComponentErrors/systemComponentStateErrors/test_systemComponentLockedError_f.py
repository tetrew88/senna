"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentLockedError import *

class Test_systemComponentLockedError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentLockedError

            attribute:
                systemComponentLockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentLockedError(self, readOnly: bool = False):
        return SystemComponentLockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentLockedError",
            event="system component locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLockedError",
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
            self.systemComponentLockedError = self.build_systemComponentLockedError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentLockedError.set_target_from_instance(source) == True
        assert self.systemComponentLockedError.targetId == 55
        assert self.systemComponentLockedError.targetClassUuid == source.uuid
        assert self.systemComponentLockedError.targetComponentName == source.componentName
        assert self.systemComponentLockedError.targetComponentType == source.componentType
        assert self.systemComponentLockedError.targetSystemId == source.systemId

        assert self.systemComponentLockedError.treat() == True
        assert self.systemComponentLockedError.processed == True
        assert self.systemComponentLockedError.untreat() == True
        assert self.systemComponentLockedError.processed == False

        assert self.systemComponentLockedError.lock() == True
        assert self.systemComponentLockedError.set_target_from_instance(source) == False
        assert self.systemComponentLockedError.update({"targetId": 1}) == False
        assert self.systemComponentLockedError.unlock() == True
        assert self.systemComponentLockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentLockedError
        except SystemComponentLockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.systemComponentLockedError
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentLockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentLockedError
        with self.assertRaises(ClassStateError):
            raise self.systemComponentLockedError
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentLockedError
        with self.assertRaises(ClassError):
            raise self.systemComponentLockedError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentLockedError
        with self.assertRaises(Error):
            raise self.systemComponentLockedError
        with self.assertRaises(Event):
            raise self.systemComponentLockedError
        with self.assertRaises(Exception):
            raise self.systemComponentLockedError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentLockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentLockedError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentLockedError.__init_from_json__(received.to_json())

        assert received == self.systemComponentLockedError
        assert received.checksum == self.systemComponentLockedError.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentLockedError(readOnly=False)
        assert target.from_bytes(self.systemComponentLockedError.to_bytes()) == True
        assert target == self.systemComponentLockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentLockedError.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentLockedError = SystemComponentLockedError(readOnly=False)
            assert alteredSystemComponentLockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentLockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentLockedError.clone(readOnly=False)
        assert clone != self.systemComponentLockedError

        clone._uuid = self.systemComponentLockedError.uuid
        clone._instantiationDatetime = self.systemComponentLockedError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentLockedError.lastModificationDatetime
        assert clone == self.systemComponentLockedError
        assert self.systemComponentLockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentLockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentLockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentLockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentLockedError.to_dict()) == True
        assert target.checksum == self.systemComponentLockedError.checksum
