"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveUpdated import *

class Test_operatingSystemTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTimeToLiveUpdated

            attribute:
                operatingSystemTimeToLiveUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTimeToLiveUpdated(self, readOnly: bool = False):
        return OperatingSystemTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="operatingSystemTimeToLiveUpdated",
            event="operating system time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTimeToLiveUpdated",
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
            self.operatingSystemTimeToLiveUpdated = self.build_operatingSystemTimeToLiveUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemTimeToLiveUpdated.targetId == 55
        assert self.operatingSystemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTimeToLiveUpdated.treat() == True
        assert self.operatingSystemTimeToLiveUpdated.processed == True
        assert self.operatingSystemTimeToLiveUpdated.untreat() == True
        assert self.operatingSystemTimeToLiveUpdated.processed == False

        assert self.operatingSystemTimeToLiveUpdated.lock() == True
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(source) == False
        assert self.operatingSystemTimeToLiveUpdated.update({"targetId": 1}) == False
        assert self.operatingSystemTimeToLiveUpdated.unlock() == True
        assert self.operatingSystemTimeToLiveUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTimeToLiveUpdated
        except OperatingSystemTimeToLiveUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(Event):
            raise self.operatingSystemTimeToLiveUpdated
        with self.assertRaises(Exception):
            raise self.operatingSystemTimeToLiveUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTimeToLiveUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTimeToLiveUpdated.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTimeToLiveUpdated
        assert received.checksum == self.operatingSystemTimeToLiveUpdated.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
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

        target = OperatingSystemTimeToLiveUpdated(readOnly=False)
        assert target.from_bytes(self.operatingSystemTimeToLiveUpdated.to_bytes()) == True
        assert target == self.operatingSystemTimeToLiveUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTimeToLiveUpdated.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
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
            alteredOperatingSystemTimeToLiveUpdated = OperatingSystemTimeToLiveUpdated(readOnly=False)
            assert alteredOperatingSystemTimeToLiveUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTimeToLiveUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTimeToLiveUpdated.clone(readOnly=False)
        assert clone != self.operatingSystemTimeToLiveUpdated

        clone._uuid = self.operatingSystemTimeToLiveUpdated.uuid
        clone._instantiationDatetime = self.operatingSystemTimeToLiveUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTimeToLiveUpdated.lastModificationDatetime
        assert clone == self.operatingSystemTimeToLiveUpdated
        assert self.operatingSystemTimeToLiveUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTimeToLiveUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTimeToLiveUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTimeToLiveUpdated.to_dict()) == True
        assert target.checksum == self.operatingSystemTimeToLiveUpdated.checksum
