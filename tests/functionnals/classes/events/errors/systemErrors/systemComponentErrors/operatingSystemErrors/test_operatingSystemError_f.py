"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemError import *
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *

class Test_operatingSystemError_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemError

            attribute:
                operatingSystemError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_operatingSystemError(self, readOnly: bool = False):
        return OperatingSystemError(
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
            eventType="operatingSystemError",
            event="operating system error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemError",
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
            self.operatingSystemError = self.build_operatingSystemError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemError.set_target_from_instance(source) == True
        assert self.operatingSystemError.targetId == 55
        assert self.operatingSystemError.targetClassUuid == source.uuid
        assert self.operatingSystemError.targetComponentName == source.componentName
        assert self.operatingSystemError.targetComponentType == source.componentType
        assert self.operatingSystemError.targetSystemId == source.systemId
        assert self.operatingSystemError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemError.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemError.treat() == True
        assert self.operatingSystemError.processed == True
        assert self.operatingSystemError.untreat() == True
        assert self.operatingSystemError.processed == False

        assert self.operatingSystemError.lock() == True
        assert self.operatingSystemError.set_target_from_instance(source) == False
        assert self.operatingSystemError.update({"targetId": 1}) == False
        assert self.operatingSystemError.unlock() == True
        assert self.operatingSystemError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemError
        except OperatingSystemError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.operatingSystemError
        with self.assertRaises(ClassError):
            raise self.operatingSystemError
        with self.assertRaises(Error):
            raise self.operatingSystemError
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemError
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemError
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemError
        with self.assertRaises(Event):
            raise self.operatingSystemError
        with self.assertRaises(Exception):
            raise self.operatingSystemError

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemError.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemError.__init_from_json__(received.to_json())

        assert received == self.operatingSystemError
        assert received.checksum == self.operatingSystemError.checksum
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

        target = OperatingSystemError(readOnly=False)
        assert target.from_bytes(self.operatingSystemError.to_bytes()) == True
        assert target == self.operatingSystemError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemError.to_dict()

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
            alteredOperatingSystemError = OperatingSystemError(readOnly=False)
            assert alteredOperatingSystemError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemError.clone(readOnly=False)
        assert clone != self.operatingSystemError

        clone._uuid = self.operatingSystemError.uuid
        clone._instantiationDatetime = self.operatingSystemError.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemError.lastModificationDatetime
        assert clone == self.operatingSystemError
        assert self.operatingSystemError.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemError(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemError.to_dict()) == True
        assert target.checksum == self.operatingSystemError.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainOperatingSystem(id=70)
        assert self.operatingSystemError.set_target_from_instance(mainInstance) == True
        assert self.operatingSystemError.targetId == 70
        assert self.operatingSystemError.targetClassName == "MainOperatingSystem"
        assert self.operatingSystemError.isConform == True
