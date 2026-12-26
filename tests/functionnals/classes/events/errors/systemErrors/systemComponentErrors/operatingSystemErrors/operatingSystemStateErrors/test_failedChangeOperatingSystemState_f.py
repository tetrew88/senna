"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemState import *

class Test_failedChangeOperatingSystemState_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeOperatingSystemState

            attribute:
                failedChangeOperatingSystemState: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeOperatingSystemState(self, readOnly: bool = False):
        return FailedChangeOperatingSystemState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedChangeOperatingSystemState",
            event="failed change operating system state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeOperatingSystemState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeOperatingSystemState",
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
            self.failedChangeOperatingSystemState = self.build_failedChangeOperatingSystemState()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemState.set_target_from_instance(source) == True
        assert self.failedChangeOperatingSystemState.targetId == 55
        assert self.failedChangeOperatingSystemState.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemState.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemState.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemState.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemState.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemState.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedChangeOperatingSystemState.treat() == True
        assert self.failedChangeOperatingSystemState.processed == True
        assert self.failedChangeOperatingSystemState.untreat() == True
        assert self.failedChangeOperatingSystemState.processed == False

        assert self.failedChangeOperatingSystemState.lock() == True
        assert self.failedChangeOperatingSystemState.set_target_from_instance(source) == False
        assert self.failedChangeOperatingSystemState.update({"targetId": 1}) == False
        assert self.failedChangeOperatingSystemState.unlock() == True
        assert self.failedChangeOperatingSystemState.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeOperatingSystemState
        except FailedChangeOperatingSystemState as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(OperatingSystemError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(ClassStateError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(ClassError):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(ClassEvent):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(Error):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(Event):
            raise self.failedChangeOperatingSystemState
        with self.assertRaises(Exception):
            raise self.failedChangeOperatingSystemState

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeOperatingSystemState

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeOperatingSystemState.__init_from_bytes__(received.to_bytes())
                received = FailedChangeOperatingSystemState.__init_from_json__(received.to_json())

        assert received == self.failedChangeOperatingSystemState
        assert received.checksum == self.failedChangeOperatingSystemState.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetOperatingSystemRelease == "11"
        assert received.targetOperatingSystemVersion == "10.0.26100"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedChangeOperatingSystemState(readOnly=False)
        assert target.from_bytes(self.failedChangeOperatingSystemState.to_bytes()) == True
        assert target == self.failedChangeOperatingSystemState

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeOperatingSystemState.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedChangeOperatingSystemState = FailedChangeOperatingSystemState(readOnly=False)
            assert alteredFailedChangeOperatingSystemState.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeOperatingSystemState.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeOperatingSystemState.clone(readOnly=False)
        assert clone != self.failedChangeOperatingSystemState

        clone._uuid = self.failedChangeOperatingSystemState.uuid
        clone._instantiationDatetime = self.failedChangeOperatingSystemState.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeOperatingSystemState.lastModificationDatetime
        assert clone == self.failedChangeOperatingSystemState
        assert self.failedChangeOperatingSystemState.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeOperatingSystemState.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeOperatingSystemState(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeOperatingSystemState.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeOperatingSystemState.to_dict()) == True
        assert target.checksum == self.failedChangeOperatingSystemState.checksum
