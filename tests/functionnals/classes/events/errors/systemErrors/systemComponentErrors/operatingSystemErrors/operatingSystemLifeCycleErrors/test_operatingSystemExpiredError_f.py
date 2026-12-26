"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemExpiredError import *

class Test_operatingSystemExpiredError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemExpiredError

            attribute:
                operatingSystemExpiredError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemExpiredError(self, readOnly: bool = False):
        return OperatingSystemExpiredError(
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
            eventType="operatingSystemExpiredError",
            event="operating system expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExpiredError",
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
            self.operatingSystemExpiredError = self.build_operatingSystemExpiredError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemExpiredError.set_target_from_instance(source) == True
        assert self.operatingSystemExpiredError.targetId == 55
        assert self.operatingSystemExpiredError.targetClassUuid == source.uuid
        assert self.operatingSystemExpiredError.targetComponentName == source.componentName
        assert self.operatingSystemExpiredError.targetComponentType == source.componentType
        assert self.operatingSystemExpiredError.targetSystemId == source.systemId
        assert self.operatingSystemExpiredError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpiredError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemExpiredError.treat() == True
        assert self.operatingSystemExpiredError.processed == True
        assert self.operatingSystemExpiredError.untreat() == True
        assert self.operatingSystemExpiredError.processed == False

        assert self.operatingSystemExpiredError.lock() == True
        assert self.operatingSystemExpiredError.set_target_from_instance(source) == False
        assert self.operatingSystemExpiredError.update({"targetId": 1}) == False
        assert self.operatingSystemExpiredError.unlock() == True
        assert self.operatingSystemExpiredError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemExpiredError
        except OperatingSystemExpiredError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(OperatingSystemError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemExpiredError
        with self.assertRaises(ClassError):
            raise self.operatingSystemExpiredError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemExpiredError
        with self.assertRaises(Error):
            raise self.operatingSystemExpiredError
        with self.assertRaises(Event):
            raise self.operatingSystemExpiredError
        with self.assertRaises(Exception):
            raise self.operatingSystemExpiredError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemExpiredError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemExpiredError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemExpiredError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemExpiredError
        assert received.checksum == self.operatingSystemExpiredError.checksum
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

        target = OperatingSystemExpiredError(readOnly=False)
        assert target.from_bytes(self.operatingSystemExpiredError.to_bytes()) == True
        assert target == self.operatingSystemExpiredError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemExpiredError.to_dict()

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
            alteredOperatingSystemExpiredError = OperatingSystemExpiredError(readOnly=False)
            assert alteredOperatingSystemExpiredError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemExpiredError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemExpiredError.clone(readOnly=False)
        assert clone != self.operatingSystemExpiredError

        clone._uuid = self.operatingSystemExpiredError.uuid
        clone._instantiationDatetime = self.operatingSystemExpiredError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemExpiredError.lastModificationDatetime
        assert clone == self.operatingSystemExpiredError
        assert self.operatingSystemExpiredError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemExpiredError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemExpiredError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemExpiredError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemExpiredError.to_dict()) == True
        assert target.checksum == self.operatingSystemExpiredError.checksum
