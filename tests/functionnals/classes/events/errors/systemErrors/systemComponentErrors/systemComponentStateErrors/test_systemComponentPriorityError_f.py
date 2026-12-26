"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentPriorityError import *

class Test_systemComponentPriorityError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentPriorityError

            attribute:
                systemComponentPriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentPriorityError(self, readOnly: bool = False):
        return SystemComponentPriorityError(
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
            eventType="systemComponentPriorityError",
            event="system component priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentPriorityError",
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
            self.systemComponentPriorityError = self.build_systemComponentPriorityError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentPriorityError.set_target_from_instance(source) == True
        assert self.systemComponentPriorityError.targetId == 55
        assert self.systemComponentPriorityError.targetClassUuid == source.uuid
        assert self.systemComponentPriorityError.targetComponentName == source.componentName
        assert self.systemComponentPriorityError.targetComponentType == source.componentType
        assert self.systemComponentPriorityError.targetSystemId == source.systemId

        assert self.systemComponentPriorityError.treat() == True
        assert self.systemComponentPriorityError.processed == True
        assert self.systemComponentPriorityError.untreat() == True
        assert self.systemComponentPriorityError.processed == False

        assert self.systemComponentPriorityError.lock() == True
        assert self.systemComponentPriorityError.set_target_from_instance(source) == False
        assert self.systemComponentPriorityError.update({"targetId": 1}) == False
        assert self.systemComponentPriorityError.unlock() == True
        assert self.systemComponentPriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentPriorityError
        except SystemComponentPriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.systemComponentPriorityError
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentPriorityError
        with self.assertRaises(ClassStateError):
            raise self.systemComponentPriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentPriorityError
        with self.assertRaises(ClassError):
            raise self.systemComponentPriorityError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentPriorityError
        with self.assertRaises(Error):
            raise self.systemComponentPriorityError
        with self.assertRaises(Event):
            raise self.systemComponentPriorityError
        with self.assertRaises(Exception):
            raise self.systemComponentPriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentPriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentPriorityError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentPriorityError.__init_from_json__(received.to_json())

        assert received == self.systemComponentPriorityError
        assert received.checksum == self.systemComponentPriorityError.checksum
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

        target = SystemComponentPriorityError(readOnly=False)
        assert target.from_bytes(self.systemComponentPriorityError.to_bytes()) == True
        assert target == self.systemComponentPriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentPriorityError.to_dict()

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
            alteredSystemComponentPriorityError = SystemComponentPriorityError(readOnly=False)
            assert alteredSystemComponentPriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentPriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentPriorityError.clone(readOnly=False)
        assert clone != self.systemComponentPriorityError

        clone._uuid = self.systemComponentPriorityError.uuid
        clone._instantiationDatetime = self.systemComponentPriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentPriorityError.lastModificationDatetime
        assert clone == self.systemComponentPriorityError
        assert self.systemComponentPriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentPriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentPriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentPriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentPriorityError.to_dict()) == True
        assert target.checksum == self.systemComponentPriorityError.checksum
