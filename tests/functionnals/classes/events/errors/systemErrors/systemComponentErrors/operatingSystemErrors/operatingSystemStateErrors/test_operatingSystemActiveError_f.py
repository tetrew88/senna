"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *

class Test_operatingSystemActiveError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemActiveError

            attribute:
                operatingSystemActiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemActiveError(self, readOnly: bool = False):
        return OperatingSystemActiveError(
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
            eventType="operatingSystemActiveError",
            event="operating system active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemActiveError",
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
            self.operatingSystemActiveError = self.build_operatingSystemActiveError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemActiveError.set_target_from_instance(source) == True
        assert self.operatingSystemActiveError.targetId == 55
        assert self.operatingSystemActiveError.targetClassUuid == source.uuid
        assert self.operatingSystemActiveError.targetComponentName == source.componentName
        assert self.operatingSystemActiveError.targetComponentType == source.componentType
        assert self.operatingSystemActiveError.targetSystemId == source.systemId
        assert self.operatingSystemActiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemActiveError.treat() == True
        assert self.operatingSystemActiveError.processed == True
        assert self.operatingSystemActiveError.untreat() == True
        assert self.operatingSystemActiveError.processed == False

        assert self.operatingSystemActiveError.lock() == True
        assert self.operatingSystemActiveError.set_target_from_instance(source) == False
        assert self.operatingSystemActiveError.update({"targetId": 1}) == False
        assert self.operatingSystemActiveError.unlock() == True
        assert self.operatingSystemActiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemActiveError
        except OperatingSystemActiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.operatingSystemActiveError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemActiveError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise self.operatingSystemActiveError
        with self.assertRaises(SystemComponentStateError):
            raise self.operatingSystemActiveError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemActiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemActiveError
        with self.assertRaises(ClassStateError):
            raise self.operatingSystemActiveError
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemActiveError
        with self.assertRaises(ClassError):
            raise self.operatingSystemActiveError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemActiveError
        with self.assertRaises(Error):
            raise self.operatingSystemActiveError
        with self.assertRaises(Event):
            raise self.operatingSystemActiveError
        with self.assertRaises(Exception):
            raise self.operatingSystemActiveError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemActiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemActiveError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemActiveError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemActiveError
        assert received.checksum == self.operatingSystemActiveError.checksum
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

        target = OperatingSystemActiveError(readOnly=False)
        assert target.from_bytes(self.operatingSystemActiveError.to_bytes()) == True
        assert target == self.operatingSystemActiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemActiveError.to_dict()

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
            alteredOperatingSystemActiveError = OperatingSystemActiveError(readOnly=False)
            assert alteredOperatingSystemActiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemActiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemActiveError.clone(readOnly=False)
        assert clone != self.operatingSystemActiveError

        clone._uuid = self.operatingSystemActiveError.uuid
        clone._instantiationDatetime = self.operatingSystemActiveError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemActiveError.lastModificationDatetime
        assert clone == self.operatingSystemActiveError
        assert self.operatingSystemActiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemActiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemActiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemActiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemActiveError.to_dict()) == True
        assert target.checksum == self.operatingSystemActiveError.checksum
