"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsEvent import *

class Test_operatingSystemTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsEvent

            attribute:
                operatingSystemTagsEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTagsEvent(self, readOnly: bool = False):
        return OperatingSystemTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="operatingSystemTagsEvent",
            event="operating system tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagsEvent",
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
            self.operatingSystemTagsEvent = self.build_operatingSystemTagsEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTagsEvent.set_target_from_instance(source) == True
        assert self.operatingSystemTagsEvent.targetId == 55
        assert self.operatingSystemTagsEvent.targetClassUuid == source.uuid
        assert self.operatingSystemTagsEvent.targetComponentName == source.componentName
        assert self.operatingSystemTagsEvent.targetComponentType == source.componentType
        assert self.operatingSystemTagsEvent.targetSystemId == source.systemId
        assert self.operatingSystemTagsEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagsEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTagsEvent.treat() == True
        assert self.operatingSystemTagsEvent.processed == True
        assert self.operatingSystemTagsEvent.untreat() == True
        assert self.operatingSystemTagsEvent.processed == False

        assert self.operatingSystemTagsEvent.lock() == True
        assert self.operatingSystemTagsEvent.set_target_from_instance(source) == False
        assert self.operatingSystemTagsEvent.update({"targetId": 1}) == False
        assert self.operatingSystemTagsEvent.unlock() == True
        assert self.operatingSystemTagsEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTagsEvent
        except OperatingSystemTagsEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(Event):
            raise self.operatingSystemTagsEvent
        with self.assertRaises(Exception):
            raise self.operatingSystemTagsEvent

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTagsEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTagsEvent.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTagsEvent.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTagsEvent
        assert received.checksum == self.operatingSystemTagsEvent.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = OperatingSystemTagsEvent(readOnly=False)
        assert target.from_bytes(self.operatingSystemTagsEvent.to_bytes()) == True
        assert target == self.operatingSystemTagsEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTagsEvent.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredOperatingSystemTagsEvent = OperatingSystemTagsEvent(readOnly=False)
            assert alteredOperatingSystemTagsEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTagsEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTagsEvent.clone(readOnly=False)
        assert clone != self.operatingSystemTagsEvent

        clone._uuid = self.operatingSystemTagsEvent.uuid
        clone._instantiationDatetime = self.operatingSystemTagsEvent.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTagsEvent.lastModificationDatetime
        assert clone == self.operatingSystemTagsEvent
        assert self.operatingSystemTagsEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTagsEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTagsEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTagsEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTagsEvent.to_dict()) == True
        assert target.checksum == self.operatingSystemTagsEvent.checksum
