"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentStateError import *

class Test_systemComponentStateError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentStateError

            attribute:
                systemComponentStateError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentStateError(self, readOnly: bool = False):
        return SystemComponentStateError(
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
            eventType="systemComponentStateError",
            event="system component state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStateError",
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
            self.systemComponentStateError = self.build_systemComponentStateError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentStateError.set_target_from_instance(source) == True
        assert self.systemComponentStateError.targetId == 55
        assert self.systemComponentStateError.targetClassUuid == source.uuid
        assert self.systemComponentStateError.targetComponentName == source.componentName
        assert self.systemComponentStateError.targetComponentType == source.componentType
        assert self.systemComponentStateError.targetSystemId == source.systemId

        assert self.systemComponentStateError.treat() == True
        assert self.systemComponentStateError.processed == True
        assert self.systemComponentStateError.untreat() == True
        assert self.systemComponentStateError.processed == False

        assert self.systemComponentStateError.lock() == True
        assert self.systemComponentStateError.set_target_from_instance(source) == False
        assert self.systemComponentStateError.update({"targetId": 1}) == False
        assert self.systemComponentStateError.unlock() == True
        assert self.systemComponentStateError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentStateError
        except SystemComponentStateError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentStateError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentStateError
        with self.assertRaises(ClassStateError):
            raise self.systemComponentStateError
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentStateError
        with self.assertRaises(ClassError):
            raise self.systemComponentStateError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentStateError
        with self.assertRaises(Error):
            raise self.systemComponentStateError
        with self.assertRaises(Event):
            raise self.systemComponentStateError
        with self.assertRaises(Exception):
            raise self.systemComponentStateError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentStateError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentStateError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentStateError.__init_from_json__(received.to_json())

        assert received == self.systemComponentStateError
        assert received.checksum == self.systemComponentStateError.checksum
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

        target = SystemComponentStateError(readOnly=False)
        assert target.from_bytes(self.systemComponentStateError.to_bytes()) == True
        assert target == self.systemComponentStateError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentStateError.to_dict()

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
            alteredSystemComponentStateError = SystemComponentStateError(readOnly=False)
            assert alteredSystemComponentStateError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentStateError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentStateError.clone(readOnly=False)
        assert clone != self.systemComponentStateError

        clone._uuid = self.systemComponentStateError.uuid
        clone._instantiationDatetime = self.systemComponentStateError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentStateError.lastModificationDatetime
        assert clone == self.systemComponentStateError
        assert self.systemComponentStateError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentStateError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentStateError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentStateError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentStateError.to_dict()) == True
        assert target.checksum == self.systemComponentStateError.checksum
