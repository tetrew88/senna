"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemInactiveError import *

class Test_operatingSystemInactiveError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemInactiveError

            attribute:
                operatingSystemInactiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemInactiveError(self, readOnly: bool = False):
        return OperatingSystemInactiveError(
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
            eventType="operatingSystemInactiveError",
            event="operating system inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInactiveError",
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
            self.operatingSystemInactiveError = self.build_operatingSystemInactiveError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemInactiveError.set_target_from_instance(source) == True
        assert self.operatingSystemInactiveError.targetId == 55
        assert self.operatingSystemInactiveError.targetClassUuid == source.uuid
        assert self.operatingSystemInactiveError.targetComponentName == source.componentName
        assert self.operatingSystemInactiveError.targetComponentType == source.componentType
        assert self.operatingSystemInactiveError.targetSystemId == source.systemId
        assert self.operatingSystemInactiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInactiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemInactiveError.treat() == True
        assert self.operatingSystemInactiveError.processed == True
        assert self.operatingSystemInactiveError.untreat() == True
        assert self.operatingSystemInactiveError.processed == False

        assert self.operatingSystemInactiveError.lock() == True
        assert self.operatingSystemInactiveError.set_target_from_instance(source) == False
        assert self.operatingSystemInactiveError.update({"targetId": 1}) == False
        assert self.operatingSystemInactiveError.unlock() == True
        assert self.operatingSystemInactiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemInactiveError
        except OperatingSystemInactiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemInactiveError
        with self.assertRaises(ClassStateError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemInactiveError
        with self.assertRaises(ClassError):
            raise self.operatingSystemInactiveError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemInactiveError
        with self.assertRaises(Error):
            raise self.operatingSystemInactiveError
        with self.assertRaises(Event):
            raise self.operatingSystemInactiveError
        with self.assertRaises(Exception):
            raise self.operatingSystemInactiveError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemInactiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemInactiveError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemInactiveError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemInactiveError
        assert received.checksum == self.operatingSystemInactiveError.checksum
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

        target = OperatingSystemInactiveError(readOnly=False)
        assert target.from_bytes(self.operatingSystemInactiveError.to_bytes()) == True
        assert target == self.operatingSystemInactiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemInactiveError.to_dict()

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
            alteredOperatingSystemInactiveError = OperatingSystemInactiveError(readOnly=False)
            assert alteredOperatingSystemInactiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemInactiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemInactiveError.clone(readOnly=False)
        assert clone != self.operatingSystemInactiveError

        clone._uuid = self.operatingSystemInactiveError.uuid
        clone._instantiationDatetime = self.operatingSystemInactiveError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemInactiveError.lastModificationDatetime
        assert clone == self.operatingSystemInactiveError
        assert self.operatingSystemInactiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemInactiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemInactiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemInactiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemInactiveError.to_dict()) == True
        assert target.checksum == self.operatingSystemInactiveError.checksum
