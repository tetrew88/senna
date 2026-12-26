"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedRefreshOperatingSystem import *

class Test_failedRefreshOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedRefreshOperatingSystem

            attribute:
                failedRefreshOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRefreshOperatingSystem(self, readOnly: bool = False):
        return FailedRefreshOperatingSystem(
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
            eventType="failedRefreshOperatingSystem",
            event="failed refresh operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshOperatingSystem",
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
            self.failedRefreshOperatingSystem = self.build_failedRefreshOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRefreshOperatingSystem.set_target_from_instance(source) == True
        assert self.failedRefreshOperatingSystem.targetId == 55
        assert self.failedRefreshOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRefreshOperatingSystem.targetComponentName == source.componentName
        assert self.failedRefreshOperatingSystem.targetComponentType == source.componentType
        assert self.failedRefreshOperatingSystem.targetSystemId == source.systemId
        assert self.failedRefreshOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRefreshOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedRefreshOperatingSystem.treat() == True
        assert self.failedRefreshOperatingSystem.processed == True
        assert self.failedRefreshOperatingSystem.untreat() == True
        assert self.failedRefreshOperatingSystem.processed == False

        assert self.failedRefreshOperatingSystem.lock() == True
        assert self.failedRefreshOperatingSystem.set_target_from_instance(source) == False
        assert self.failedRefreshOperatingSystem.update({"targetId": 1}) == False
        assert self.failedRefreshOperatingSystem.unlock() == True
        assert self.failedRefreshOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRefreshOperatingSystem
        except FailedRefreshOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(FailedRefreshSystemComponent):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(Error):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(Event):
            raise self.failedRefreshOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedRefreshOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedRefreshOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRefreshOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedRefreshOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedRefreshOperatingSystem
        assert received.checksum == self.failedRefreshOperatingSystem.checksum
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

        target = FailedRefreshOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedRefreshOperatingSystem.to_bytes()) == True
        assert target == self.failedRefreshOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRefreshOperatingSystem.to_dict()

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
            alteredFailedRefreshOperatingSystem = FailedRefreshOperatingSystem(readOnly=False)
            assert alteredFailedRefreshOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRefreshOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRefreshOperatingSystem.clone(readOnly=False)
        assert clone != self.failedRefreshOperatingSystem

        clone._uuid = self.failedRefreshOperatingSystem.uuid
        clone._instantiationDatetime = self.failedRefreshOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedRefreshOperatingSystem.lastModificationDatetime
        assert clone == self.failedRefreshOperatingSystem
        assert self.failedRefreshOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRefreshOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRefreshOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRefreshOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRefreshOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedRefreshOperatingSystem.checksum
