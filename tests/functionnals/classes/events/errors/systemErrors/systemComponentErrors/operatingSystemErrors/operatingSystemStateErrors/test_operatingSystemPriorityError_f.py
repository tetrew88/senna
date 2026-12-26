"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemPriorityError import *

class Test_operatingSystemPriorityError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemPriorityError

            attribute:
                operatingSystemPriorityError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemPriorityError(self, readOnly: bool = False):
        return OperatingSystemPriorityError(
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
            eventType="operatingSystemPriorityError",
            event="operating system priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemPriorityError",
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
            self.operatingSystemPriorityError = self.build_operatingSystemPriorityError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemPriorityError.set_target_from_instance(source) == True
        assert self.operatingSystemPriorityError.targetId == 55
        assert self.operatingSystemPriorityError.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityError.targetComponentName == source.componentName
        assert self.operatingSystemPriorityError.targetComponentType == source.componentType
        assert self.operatingSystemPriorityError.targetSystemId == source.systemId
        assert self.operatingSystemPriorityError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemPriorityError.treat() == True
        assert self.operatingSystemPriorityError.processed == True
        assert self.operatingSystemPriorityError.untreat() == True
        assert self.operatingSystemPriorityError.processed == False

        assert self.operatingSystemPriorityError.lock() == True
        assert self.operatingSystemPriorityError.set_target_from_instance(source) == False
        assert self.operatingSystemPriorityError.update({"targetId": 1}) == False
        assert self.operatingSystemPriorityError.unlock() == True
        assert self.operatingSystemPriorityError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemPriorityError
        except OperatingSystemPriorityError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemPriorityError
        with self.assertRaises(ClassStateError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(ClassStateEvent):
            raise self.operatingSystemPriorityError
        with self.assertRaises(ClassError):
            raise self.operatingSystemPriorityError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemPriorityError
        with self.assertRaises(Error):
            raise self.operatingSystemPriorityError
        with self.assertRaises(Event):
            raise self.operatingSystemPriorityError
        with self.assertRaises(Exception):
            raise self.operatingSystemPriorityError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemPriorityError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemPriorityError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemPriorityError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemPriorityError
        assert received.checksum == self.operatingSystemPriorityError.checksum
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

        target = OperatingSystemPriorityError(readOnly=False)
        assert target.from_bytes(self.operatingSystemPriorityError.to_bytes()) == True
        assert target == self.operatingSystemPriorityError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemPriorityError.to_dict()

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
            alteredOperatingSystemPriorityError = OperatingSystemPriorityError(readOnly=False)
            assert alteredOperatingSystemPriorityError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemPriorityError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemPriorityError.clone(readOnly=False)
        assert clone != self.operatingSystemPriorityError

        clone._uuid = self.operatingSystemPriorityError.uuid
        clone._instantiationDatetime = self.operatingSystemPriorityError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemPriorityError.lastModificationDatetime
        assert clone == self.operatingSystemPriorityError
        assert self.operatingSystemPriorityError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemPriorityError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemPriorityError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemPriorityError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemPriorityError.to_dict()) == True
        assert target.checksum == self.operatingSystemPriorityError.checksum
