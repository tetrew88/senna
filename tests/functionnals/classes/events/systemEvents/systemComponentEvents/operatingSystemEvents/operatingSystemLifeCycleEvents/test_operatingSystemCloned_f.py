"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCloned import *

class Test_operatingSystemCloned_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemCloned

            attribute:
                operatingSystemCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemCloned(self, readOnly: bool = False):
        return OperatingSystemCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="operatingSystemCloned",
            event="operating system cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemCloned",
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
            self.operatingSystemCloned = self.build_operatingSystemCloned()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemCloned.set_target_from_instance(source) == True
        assert self.operatingSystemCloned.targetId == 55
        assert self.operatingSystemCloned.targetClassUuid == source.uuid
        assert self.operatingSystemCloned.targetComponentName == source.componentName
        assert self.operatingSystemCloned.targetComponentType == source.componentType
        assert self.operatingSystemCloned.targetSystemId == source.systemId
        assert self.operatingSystemCloned.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemCloned.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemCloned.treat() == True
        assert self.operatingSystemCloned.processed == True
        assert self.operatingSystemCloned.untreat() == True
        assert self.operatingSystemCloned.processed == False

        assert self.operatingSystemCloned.lock() == True
        assert self.operatingSystemCloned.set_target_from_instance(source) == False
        assert self.operatingSystemCloned.update({"targetId": 1}) == False
        assert self.operatingSystemCloned.unlock() == True
        assert self.operatingSystemCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemCloned
        except OperatingSystemCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(SystemComponentCloned):
            raise self.operatingSystemCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemCloned
        with self.assertRaises(Event):
            raise self.operatingSystemCloned
        with self.assertRaises(Exception):
            raise self.operatingSystemCloned

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemCloned.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemCloned.__init_from_json__(received.to_json())

        assert received == self.operatingSystemCloned
        assert received.checksum == self.operatingSystemCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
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

        target = OperatingSystemCloned(readOnly=False)
        assert target.from_bytes(self.operatingSystemCloned.to_bytes()) == True
        assert target == self.operatingSystemCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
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
            alteredOperatingSystemCloned = OperatingSystemCloned(readOnly=False)
            assert alteredOperatingSystemCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemCloned.clone(readOnly=False)
        assert clone != self.operatingSystemCloned

        clone._uuid = self.operatingSystemCloned.uuid
        clone._instantiationDatetime = self.operatingSystemCloned.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemCloned.lastModificationDatetime
        assert clone == self.operatingSystemCloned
        assert self.operatingSystemCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemCloned.to_dict()) == True
        assert target.checksum == self.operatingSystemCloned.checksum
