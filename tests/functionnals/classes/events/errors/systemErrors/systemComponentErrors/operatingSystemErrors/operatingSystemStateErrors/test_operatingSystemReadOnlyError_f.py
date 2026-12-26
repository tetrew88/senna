"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemReadOnlyError import *

class Test_operatingSystemReadOnlyError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemReadOnlyError

            attribute:
                operatingSystemReadOnlyError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemReadOnlyError(self, readOnly: bool = False):
        return OperatingSystemReadOnlyError(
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
            eventType="operatingSystemReadOnlyError",
            event="operating system read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemReadOnlyError",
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
            self.operatingSystemReadOnlyError = self.build_operatingSystemReadOnlyError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemReadOnlyError.set_target_from_instance(source) == True
        assert self.operatingSystemReadOnlyError.targetId == 55
        assert self.operatingSystemReadOnlyError.targetClassUuid == source.uuid
        assert self.operatingSystemReadOnlyError.targetComponentName == source.componentName
        assert self.operatingSystemReadOnlyError.targetComponentType == source.componentType
        assert self.operatingSystemReadOnlyError.targetSystemId == source.systemId
        assert self.operatingSystemReadOnlyError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemReadOnlyError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemReadOnlyError.treat() == True
        assert self.operatingSystemReadOnlyError.processed == True
        assert self.operatingSystemReadOnlyError.untreat() == True
        assert self.operatingSystemReadOnlyError.processed == False

        assert self.operatingSystemReadOnlyError.lock() == True
        assert self.operatingSystemReadOnlyError.set_target_from_instance(source) == False
        assert self.operatingSystemReadOnlyError.update({"targetId": 1}) == False
        assert self.operatingSystemReadOnlyError.unlock() == True
        assert self.operatingSystemReadOnlyError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemReadOnlyError
        except OperatingSystemReadOnlyError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(ClassStateError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(ClassError):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(Error):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(Event):
            raise self.operatingSystemReadOnlyError
        with self.assertRaises(Exception):
            raise self.operatingSystemReadOnlyError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemReadOnlyError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemReadOnlyError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemReadOnlyError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemReadOnlyError
        assert received.checksum == self.operatingSystemReadOnlyError.checksum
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

        target = OperatingSystemReadOnlyError(readOnly=False)
        assert target.from_bytes(self.operatingSystemReadOnlyError.to_bytes()) == True
        assert target == self.operatingSystemReadOnlyError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemReadOnlyError.to_dict()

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
            alteredOperatingSystemReadOnlyError = OperatingSystemReadOnlyError(readOnly=False)
            assert alteredOperatingSystemReadOnlyError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemReadOnlyError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemReadOnlyError.clone(readOnly=False)
        assert clone != self.operatingSystemReadOnlyError

        clone._uuid = self.operatingSystemReadOnlyError.uuid
        clone._instantiationDatetime = self.operatingSystemReadOnlyError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemReadOnlyError.lastModificationDatetime
        assert clone == self.operatingSystemReadOnlyError
        assert self.operatingSystemReadOnlyError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemReadOnlyError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemReadOnlyError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemReadOnlyError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemReadOnlyError.to_dict()) == True
        assert target.checksum == self.operatingSystemReadOnlyError.checksum
