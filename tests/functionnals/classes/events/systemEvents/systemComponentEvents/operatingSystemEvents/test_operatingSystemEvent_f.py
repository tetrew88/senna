"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemEvent import *
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *

class Test_operatingSystemEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemEvent

            attribute:
                operatingSystemEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_operatingSystemEvent(self, readOnly: bool = False):
        return OperatingSystemEvent(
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
            eventType="operatingSystemEvent",
            event="operating system event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemEvent",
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
            self.operatingSystemEvent = self.build_operatingSystemEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemEvent.set_target_from_instance(source) == True
        assert self.operatingSystemEvent.targetId == 55
        assert self.operatingSystemEvent.targetClassUuid == source.uuid
        assert self.operatingSystemEvent.targetComponentName == source.componentName
        assert self.operatingSystemEvent.targetComponentType == source.componentType
        assert self.operatingSystemEvent.targetSystemId == source.systemId
        assert self.operatingSystemEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemEvent.treat() == True
        assert self.operatingSystemEvent.processed == True
        assert self.operatingSystemEvent.untreat() == True
        assert self.operatingSystemEvent.processed == False

        assert self.operatingSystemEvent.lock() == True
        assert self.operatingSystemEvent.set_target_from_instance(source) == False
        assert self.operatingSystemEvent.update({"targetId": 1}) == False
        assert self.operatingSystemEvent.unlock() == True
        assert self.operatingSystemEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemEvent
        except OperatingSystemEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemEvent
        with self.assertRaises(Event):
            raise self.operatingSystemEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemEvent
        assert received.checksum == self.operatingSystemEvent.checksum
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

        target = OperatingSystemEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemEvent.to_bytes()) == True
        assert target == self.operatingSystemEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemEvent.to_dict()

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
            alteredOperatingSystemEvent = OperatingSystemEvent(readOnly=False)
            assert alteredOperatingSystemEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemEvent.clone(readOnly=False)
        assert clone != self.operatingSystemEvent

        clone._uuid = self.operatingSystemEvent.uuid
        clone._instantiationDatetime = self.operatingSystemEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemEvent.lastModificationDatetime
        assert clone == self.operatingSystemEvent
        assert self.operatingSystemEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainOperatingSystem(id=70)
        assert self.operatingSystemEvent.set_target_from_instance(mainInstance) == True
        assert self.operatingSystemEvent.targetId == 70
        assert self.operatingSystemEvent.targetClassName == "MainOperatingSystem"
        assert self.operatingSystemEvent.isConform == True
