"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveResetted import *

class Test_operatingSystemTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTimeToLiveResetted

            attribute:
                operatingSystemTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTimeToLiveResetted(self, readOnly: bool = False):
        return OperatingSystemTimeToLiveResetted(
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
            eventType="operatingSystemTimeToLiveResetted",
            event="operating system time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTimeToLiveResetted",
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
            self.operatingSystemTimeToLiveResetted = self.build_operatingSystemTimeToLiveResetted()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.operatingSystemTimeToLiveResetted.targetId == 55
        assert self.operatingSystemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveResetted.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveResetted.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveResetted.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveResetted.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTimeToLiveResetted.treat() == True
        assert self.operatingSystemTimeToLiveResetted.processed == True
        assert self.operatingSystemTimeToLiveResetted.untreat() == True
        assert self.operatingSystemTimeToLiveResetted.processed == False

        assert self.operatingSystemTimeToLiveResetted.lock() == True
        assert self.operatingSystemTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.operatingSystemTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.operatingSystemTimeToLiveResetted.unlock() == True
        assert self.operatingSystemTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTimeToLiveResetted
        except OperatingSystemTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTimeToLiveUpdated):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.operatingSystemTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.operatingSystemTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTimeToLiveResetted
        assert received.checksum == self.operatingSystemTimeToLiveResetted.checksum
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

        target = OperatingSystemTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.operatingSystemTimeToLiveResetted.to_bytes()) == True
        assert target == self.operatingSystemTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTimeToLiveResetted.to_dict()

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
            alteredOperatingSystemTimeToLiveResetted = OperatingSystemTimeToLiveResetted(readOnly=False)
            assert alteredOperatingSystemTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.operatingSystemTimeToLiveResetted

        clone._uuid = self.operatingSystemTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.operatingSystemTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTimeToLiveResetted.lastModificationDatetime
        assert clone == self.operatingSystemTimeToLiveResetted
        assert self.operatingSystemTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.operatingSystemTimeToLiveResetted.checksum
