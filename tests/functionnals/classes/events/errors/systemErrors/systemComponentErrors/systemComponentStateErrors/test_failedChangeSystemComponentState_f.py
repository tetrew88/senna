"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentState import *

class Test_failedChangeSystemComponentState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemComponentState

            attribute:
                failedChangeSystemComponentState: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeSystemComponentState(self, readOnly: bool = False):
        return FailedChangeSystemComponentState(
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
            eventType="failedChangeSystemComponentState",
            event="failed change system component state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemComponentState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemComponentState",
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
            self.failedChangeSystemComponentState = self.build_failedChangeSystemComponentState()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeSystemComponentState.set_target_from_instance(source) == True
        assert self.failedChangeSystemComponentState.targetId == 55
        assert self.failedChangeSystemComponentState.targetClassUuid == source.uuid
        assert self.failedChangeSystemComponentState.targetComponentName == source.componentName
        assert self.failedChangeSystemComponentState.targetComponentType == source.componentType
        assert self.failedChangeSystemComponentState.targetSystemId == source.systemId

        assert self.failedChangeSystemComponentState.treat() == True
        assert self.failedChangeSystemComponentState.processed == True
        assert self.failedChangeSystemComponentState.untreat() == True
        assert self.failedChangeSystemComponentState.processed == False

        assert self.failedChangeSystemComponentState.lock() == True
        assert self.failedChangeSystemComponentState.set_target_from_instance(source) == False
        assert self.failedChangeSystemComponentState.update({"targetId": 1}) == False
        assert self.failedChangeSystemComponentState.unlock() == True
        assert self.failedChangeSystemComponentState.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeSystemComponentState
        except FailedChangeSystemComponentState as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(ClassStateError):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(ClassError):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(ClassEvent):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(Error):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(Event):
            raise self.failedChangeSystemComponentState
        with self.assertRaises(Exception):
            raise self.failedChangeSystemComponentState

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeSystemComponentState

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeSystemComponentState.__init_from_bytes__(received.to_bytes())
                received = FailedChangeSystemComponentState.__init_from_json__(received.to_json())

        assert received == self.failedChangeSystemComponentState
        assert received.checksum == self.failedChangeSystemComponentState.checksum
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

        target = FailedChangeSystemComponentState(readOnly=False)
        assert target.from_bytes(self.failedChangeSystemComponentState.to_bytes()) == True
        assert target == self.failedChangeSystemComponentState

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeSystemComponentState.to_dict()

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
            alteredFailedChangeSystemComponentState = FailedChangeSystemComponentState(readOnly=False)
            assert alteredFailedChangeSystemComponentState.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeSystemComponentState.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeSystemComponentState.clone(readOnly=False)
        assert clone != self.failedChangeSystemComponentState

        clone._uuid = self.failedChangeSystemComponentState.uuid
        clone._instantiationDatetime = self.failedChangeSystemComponentState.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeSystemComponentState.lastModificationDatetime
        assert clone == self.failedChangeSystemComponentState
        assert self.failedChangeSystemComponentState.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeSystemComponentState.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeSystemComponentState(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeSystemComponentState.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeSystemComponentState.to_dict()) == True
        assert target.checksum == self.failedChangeSystemComponentState.checksum
