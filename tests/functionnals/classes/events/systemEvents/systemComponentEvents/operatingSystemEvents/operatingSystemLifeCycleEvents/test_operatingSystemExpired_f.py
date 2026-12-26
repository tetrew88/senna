"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemExpired import *

class Test_operatingSystemExpired_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemExpired

            attribute:
                operatingSystemExpired: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemExpired(self, readOnly: bool = False):
        return OperatingSystemExpired(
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
            eventType="operatingSystemExpired",
            event="operating system expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExpired",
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
            self.operatingSystemExpired = self.build_operatingSystemExpired()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemExpired.set_target_from_instance(source) == True
        assert self.operatingSystemExpired.targetId == 55
        assert self.operatingSystemExpired.targetClassUuid == source.uuid
        assert self.operatingSystemExpired.targetComponentName == source.componentName
        assert self.operatingSystemExpired.targetComponentType == source.componentType
        assert self.operatingSystemExpired.targetSystemId == source.systemId
        assert self.operatingSystemExpired.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpired.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemExpired.treat() == True
        assert self.operatingSystemExpired.processed == True
        assert self.operatingSystemExpired.untreat() == True
        assert self.operatingSystemExpired.processed == False

        assert self.operatingSystemExpired.lock() == True
        assert self.operatingSystemExpired.set_target_from_instance(source) == False
        assert self.operatingSystemExpired.update({"targetId": 1}) == False
        assert self.operatingSystemExpired.unlock() == True
        assert self.operatingSystemExpired.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemExpired
        except OperatingSystemExpired as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(SystemComponentExpired):
            raise self.operatingSystemExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemExpired
        with self.assertRaises(Event):
            raise self.operatingSystemExpired
        with self.assertRaises(Exception):
            raise self.operatingSystemExpired

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemExpired

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemExpired.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemExpired.__init_from_json__(received.to_json())

        assert received == self.operatingSystemExpired
        assert received.checksum == self.operatingSystemExpired.checksum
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

        target = OperatingSystemExpired(readOnly=False)
        assert target.from_bytes(self.operatingSystemExpired.to_bytes()) == True
        assert target == self.operatingSystemExpired

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemExpired.to_dict()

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
            alteredOperatingSystemExpired = OperatingSystemExpired(readOnly=False)
            assert alteredOperatingSystemExpired.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemExpired.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemExpired.clone(readOnly=False)
        assert clone != self.operatingSystemExpired

        clone._uuid = self.operatingSystemExpired.uuid
        clone._instantiationDatetime = self.operatingSystemExpired.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemExpired.lastModificationDatetime
        assert clone == self.operatingSystemExpired
        assert self.operatingSystemExpired.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemExpired.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemExpired(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemExpired.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemExpired.to_dict()) == True
        assert target.checksum == self.operatingSystemExpired.checksum
