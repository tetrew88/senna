"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemInitialized import *

class Test_operatingSystemInitialized_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemInitialized

            attribute:
                operatingSystemInitialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemInitialized(self, readOnly: bool = False):
        return OperatingSystemInitialized(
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
            eventType="operatingSystemInitialized",
            event="operating system initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInitialized",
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
            self.operatingSystemInitialized = self.build_operatingSystemInitialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemInitialized.set_target_from_instance(source) == True
        assert self.operatingSystemInitialized.targetId == 55
        assert self.operatingSystemInitialized.targetClassUuid == source.uuid
        assert self.operatingSystemInitialized.targetComponentName == source.componentName
        assert self.operatingSystemInitialized.targetComponentType == source.componentType
        assert self.operatingSystemInitialized.targetSystemId == source.systemId
        assert self.operatingSystemInitialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInitialized.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemInitialized.treat() == True
        assert self.operatingSystemInitialized.processed == True
        assert self.operatingSystemInitialized.untreat() == True
        assert self.operatingSystemInitialized.processed == False

        assert self.operatingSystemInitialized.lock() == True
        assert self.operatingSystemInitialized.set_target_from_instance(source) == False
        assert self.operatingSystemInitialized.update({"targetId": 1}) == False
        assert self.operatingSystemInitialized.unlock() == True
        assert self.operatingSystemInitialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemInitialized
        except OperatingSystemInitialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise self.operatingSystemInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemInitialized
        with self.assertRaises(Event):
            raise self.operatingSystemInitialized
        with self.assertRaises(Exception):
            raise self.operatingSystemInitialized

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemInitialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemInitialized.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemInitialized.__init_from_json__(received.to_json())

        assert received == self.operatingSystemInitialized
        assert received.checksum == self.operatingSystemInitialized.checksum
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

        target = OperatingSystemInitialized(readOnly=False)
        assert target.from_bytes(self.operatingSystemInitialized.to_bytes()) == True
        assert target == self.operatingSystemInitialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemInitialized.to_dict()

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
            alteredOperatingSystemInitialized = OperatingSystemInitialized(readOnly=False)
            assert alteredOperatingSystemInitialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemInitialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemInitialized.clone(readOnly=False)
        assert clone != self.operatingSystemInitialized

        clone._uuid = self.operatingSystemInitialized.uuid
        clone._instantiationDatetime = self.operatingSystemInitialized.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemInitialized.lastModificationDatetime
        assert clone == self.operatingSystemInitialized
        assert self.operatingSystemInitialized.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemInitialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemInitialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemInitialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemInitialized.to_dict()) == True
        assert target.checksum == self.operatingSystemInitialized.checksum
