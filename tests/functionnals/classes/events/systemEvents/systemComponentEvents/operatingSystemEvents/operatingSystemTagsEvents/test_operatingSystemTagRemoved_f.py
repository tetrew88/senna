"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagRemoved import *

class Test_operatingSystemTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagRemoved

            attribute:
                operatingSystemTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemTagRemoved(self, readOnly: bool = False):
        return OperatingSystemTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="operatingSystemTagRemoved",
            event="operating system tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTagRemoved",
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
            self.operatingSystemTagRemoved = self.build_operatingSystemTagRemoved()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemTagRemoved.set_target_from_instance(source) == True
        assert self.operatingSystemTagRemoved.targetId == 55
        assert self.operatingSystemTagRemoved.targetClassUuid == source.uuid
        assert self.operatingSystemTagRemoved.targetComponentName == source.componentName
        assert self.operatingSystemTagRemoved.targetComponentType == source.componentType
        assert self.operatingSystemTagRemoved.targetSystemId == source.systemId
        assert self.operatingSystemTagRemoved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTagRemoved.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemTagRemoved.treat() == True
        assert self.operatingSystemTagRemoved.processed == True
        assert self.operatingSystemTagRemoved.untreat() == True
        assert self.operatingSystemTagRemoved.processed == False

        assert self.operatingSystemTagRemoved.lock() == True
        assert self.operatingSystemTagRemoved.set_target_from_instance(source) == False
        assert self.operatingSystemTagRemoved.update({"targetId": 1}) == False
        assert self.operatingSystemTagRemoved.unlock() == True
        assert self.operatingSystemTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemTagRemoved
        except OperatingSystemTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTagsEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(Event):
            raise self.operatingSystemTagRemoved
        with self.assertRaises(Exception):
            raise self.operatingSystemTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemTagRemoved.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemTagRemoved.__init_from_json__(received.to_json())

        assert received == self.operatingSystemTagRemoved
        assert received.checksum == self.operatingSystemTagRemoved.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = OperatingSystemTagRemoved(readOnly=False)
        assert target.from_bytes(self.operatingSystemTagRemoved.to_bytes()) == True
        assert target == self.operatingSystemTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemTagRemoved.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredOperatingSystemTagRemoved = OperatingSystemTagRemoved(readOnly=False)
            assert alteredOperatingSystemTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemTagRemoved.clone(readOnly=False)
        assert clone != self.operatingSystemTagRemoved

        clone._uuid = self.operatingSystemTagRemoved.uuid
        clone._instantiationDatetime = self.operatingSystemTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemTagRemoved.lastModificationDatetime
        assert clone == self.operatingSystemTagRemoved
        assert self.operatingSystemTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemTagRemoved.to_dict()) == True
        assert target.checksum == self.operatingSystemTagRemoved.checksum
