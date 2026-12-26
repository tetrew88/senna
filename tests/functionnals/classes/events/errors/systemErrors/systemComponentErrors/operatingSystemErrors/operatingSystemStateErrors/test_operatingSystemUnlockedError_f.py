"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemUnlockedError import *

class Test_operatingSystemUnlockedError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemUnlockedError

            attribute:
                operatingSystemUnlockedError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemUnlockedError(self, readOnly: bool = False):
        return OperatingSystemUnlockedError(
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
            eventType="operatingSystemUnlockedError",
            event="operating system unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnlockedError",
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
            self.operatingSystemUnlockedError = self.build_operatingSystemUnlockedError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemUnlockedError.set_target_from_instance(source) == True
        assert self.operatingSystemUnlockedError.targetId == 55
        assert self.operatingSystemUnlockedError.targetClassUuid == source.uuid
        assert self.operatingSystemUnlockedError.targetComponentName == source.componentName
        assert self.operatingSystemUnlockedError.targetComponentType == source.componentType
        assert self.operatingSystemUnlockedError.targetSystemId == source.systemId
        assert self.operatingSystemUnlockedError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlockedError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemUnlockedError.treat() == True
        assert self.operatingSystemUnlockedError.processed == True
        assert self.operatingSystemUnlockedError.untreat() == True
        assert self.operatingSystemUnlockedError.processed == False

        assert self.operatingSystemUnlockedError.lock() == True
        assert self.operatingSystemUnlockedError.set_target_from_instance(source) == False
        assert self.operatingSystemUnlockedError.update({"targetId": 1}) == False
        assert self.operatingSystemUnlockedError.unlock() == True
        assert self.operatingSystemUnlockedError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemUnlockedError
        except OperatingSystemUnlockedError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(ClassStateError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(ClassError):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(Error):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(Event):
            raise self.operatingSystemUnlockedError
        with self.assertRaises(Exception):
            raise self.operatingSystemUnlockedError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemUnlockedError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemUnlockedError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemUnlockedError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemUnlockedError
        assert received.checksum == self.operatingSystemUnlockedError.checksum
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

        target = OperatingSystemUnlockedError(readOnly=False)
        assert target.from_bytes(self.operatingSystemUnlockedError.to_bytes()) == True
        assert target == self.operatingSystemUnlockedError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemUnlockedError.to_dict()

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
            alteredOperatingSystemUnlockedError = OperatingSystemUnlockedError(readOnly=False)
            assert alteredOperatingSystemUnlockedError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemUnlockedError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemUnlockedError.clone(readOnly=False)
        assert clone != self.operatingSystemUnlockedError

        clone._uuid = self.operatingSystemUnlockedError.uuid
        clone._instantiationDatetime = self.operatingSystemUnlockedError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemUnlockedError.lastModificationDatetime
        assert clone == self.operatingSystemUnlockedError
        assert self.operatingSystemUnlockedError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemUnlockedError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemUnlockedError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemUnlockedError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemUnlockedError.to_dict()) == True
        assert target.checksum == self.operatingSystemUnlockedError.checksum
