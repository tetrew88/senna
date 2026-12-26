"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemRefreshed import *

class Test_operatingSystemRefreshed_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemRefreshed

            attribute:
                operatingSystemRefreshed: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemRefreshed(self, readOnly: bool = False):
        return OperatingSystemRefreshed(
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
            eventType="operatingSystemRefreshed",
            event="operating system refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemRefreshed",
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
            self.operatingSystemRefreshed = self.build_operatingSystemRefreshed()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemRefreshed.set_target_from_instance(source) == True
        assert self.operatingSystemRefreshed.targetId == 55
        assert self.operatingSystemRefreshed.targetClassUuid == source.uuid
        assert self.operatingSystemRefreshed.targetComponentName == source.componentName
        assert self.operatingSystemRefreshed.targetComponentType == source.componentType
        assert self.operatingSystemRefreshed.targetSystemId == source.systemId
        assert self.operatingSystemRefreshed.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemRefreshed.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemRefreshed.treat() == True
        assert self.operatingSystemRefreshed.processed == True
        assert self.operatingSystemRefreshed.untreat() == True
        assert self.operatingSystemRefreshed.processed == False

        assert self.operatingSystemRefreshed.lock() == True
        assert self.operatingSystemRefreshed.set_target_from_instance(source) == False
        assert self.operatingSystemRefreshed.update({"targetId": 1}) == False
        assert self.operatingSystemRefreshed.unlock() == True
        assert self.operatingSystemRefreshed.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemRefreshed
        except OperatingSystemRefreshed as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise self.operatingSystemRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemRefreshed
        with self.assertRaises(Event):
            raise self.operatingSystemRefreshed
        with self.assertRaises(Exception):
            raise self.operatingSystemRefreshed

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemRefreshed

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemRefreshed.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemRefreshed.__init_from_json__(received.to_json())

        assert received == self.operatingSystemRefreshed
        assert received.checksum == self.operatingSystemRefreshed.checksum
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

        target = OperatingSystemRefreshed(readOnly=False)
        assert target.from_bytes(self.operatingSystemRefreshed.to_bytes()) == True
        assert target == self.operatingSystemRefreshed

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemRefreshed.to_dict()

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
            alteredOperatingSystemRefreshed = OperatingSystemRefreshed(readOnly=False)
            assert alteredOperatingSystemRefreshed.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemRefreshed.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemRefreshed.clone(readOnly=False)
        assert clone != self.operatingSystemRefreshed

        clone._uuid = self.operatingSystemRefreshed.uuid
        clone._instantiationDatetime = self.operatingSystemRefreshed.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemRefreshed.lastModificationDatetime
        assert clone == self.operatingSystemRefreshed
        assert self.operatingSystemRefreshed.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemRefreshed.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemRefreshed(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemRefreshed.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemRefreshed.to_dict()) == True
        assert target.checksum == self.operatingSystemRefreshed.checksum
