"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemLifeCycleError import *

class Test_operatingSystemLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemLifeCycleError

            attribute:
                operatingSystemLifeCycleError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemLifeCycleError(self, readOnly: bool = False):
        return OperatingSystemLifeCycleError(
            id=1,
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
            eventType="operatingSystemLifeCycleError",
            event="operating system life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLifeCycleError",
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
            self.operatingSystemLifeCycleError = self.build_operatingSystemLifeCycleError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleError.set_target_from_instance(source) == True
        assert self.operatingSystemLifeCycleError.targetId == 55
        assert self.operatingSystemLifeCycleError.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleError.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleError.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleError.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemLifeCycleError.treat() == True
        assert self.operatingSystemLifeCycleError.processed == True
        assert self.operatingSystemLifeCycleError.untreat() == True
        assert self.operatingSystemLifeCycleError.processed == False

        assert self.operatingSystemLifeCycleError.lock() == True
        assert self.operatingSystemLifeCycleError.set_target_from_instance(source) == False
        assert self.operatingSystemLifeCycleError.update({"targetId": 1}) == False
        assert self.operatingSystemLifeCycleError.unlock() == True
        assert self.operatingSystemLifeCycleError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemLifeCycleError
        except OperatingSystemLifeCycleError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(ClassError):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(Error):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(Event):
            raise self.operatingSystemLifeCycleError
        with self.assertRaises(Exception):
            raise self.operatingSystemLifeCycleError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemLifeCycleError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemLifeCycleError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemLifeCycleError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemLifeCycleError
        assert received.checksum == self.operatingSystemLifeCycleError.checksum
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

        target = OperatingSystemLifeCycleError(readOnly=False)
        assert target.from_bytes(self.operatingSystemLifeCycleError.to_bytes()) == True
        assert target == self.operatingSystemLifeCycleError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemLifeCycleError.to_dict()

        for key, alteredValue in [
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
            alteredOperatingSystemLifeCycleError = OperatingSystemLifeCycleError(readOnly=False)
            assert alteredOperatingSystemLifeCycleError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemLifeCycleError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemLifeCycleError.clone(readOnly=False)
        assert clone != self.operatingSystemLifeCycleError

        clone._uuid = self.operatingSystemLifeCycleError.uuid
        clone._instantiationDatetime = self.operatingSystemLifeCycleError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemLifeCycleError.lastModificationDatetime
        assert clone == self.operatingSystemLifeCycleError
        assert self.operatingSystemLifeCycleError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemLifeCycleError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemLifeCycleError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemLifeCycleError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemLifeCycleError.to_dict()) == True
        assert target.checksum == self.operatingSystemLifeCycleError.checksum
