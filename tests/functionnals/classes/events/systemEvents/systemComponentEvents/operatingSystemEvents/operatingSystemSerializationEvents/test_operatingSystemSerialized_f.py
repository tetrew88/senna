"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerialized import *

class Test_operatingSystemSerialized_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystemSerialized

            attribute:
                operatingSystemSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_operatingSystemSerialized(self, readOnly: bool = False):
        return OperatingSystemSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemSerialized",
            event="operating system serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSerialized",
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
            self.operatingSystemSerialized = self.build_operatingSystemSerialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.operatingSystemSerialized.set_target_from_instance(source) == True
        assert self.operatingSystemSerialized.targetId == 55
        assert self.operatingSystemSerialized.targetClassUuid == source.uuid
        assert self.operatingSystemSerialized.targetComponentName == source.componentName
        assert self.operatingSystemSerialized.targetComponentType == source.componentType
        assert self.operatingSystemSerialized.targetSystemId == source.systemId
        assert self.operatingSystemSerialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerialized.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.operatingSystemSerialized.treat() == True
        assert self.operatingSystemSerialized.processed == True
        assert self.operatingSystemSerialized.untreat() == True
        assert self.operatingSystemSerialized.processed == False

        assert self.operatingSystemSerialized.lock() == True
        assert self.operatingSystemSerialized.set_target_from_instance(source) == False
        assert self.operatingSystemSerialized.update({"targetId": 1}) == False
        assert self.operatingSystemSerialized.unlock() == True
        assert self.operatingSystemSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.operatingSystemSerialized
        except OperatingSystemSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemSerializationEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(OperatingSystemEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise self.operatingSystemSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(SystemComponentEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(ClassEvent):
            raise self.operatingSystemSerialized
        with self.assertRaises(Event):
            raise self.operatingSystemSerialized
        with self.assertRaises(Exception):
            raise self.operatingSystemSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.operatingSystemSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = OperatingSystemSerialized.__init_from_bytes__(received.to_bytes())
                received = OperatingSystemSerialized.__init_from_json__(received.to_json())

        assert received == self.operatingSystemSerialized
        assert received.checksum == self.operatingSystemSerialized.checksum
        assert received.serializationFormat == "json"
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

        target = OperatingSystemSerialized(readOnly=False)
        assert target.from_bytes(self.operatingSystemSerialized.to_bytes()) == True
        assert target == self.operatingSystemSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.operatingSystemSerialized.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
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
            alteredOperatingSystemSerialized = OperatingSystemSerialized(readOnly=False)
            assert alteredOperatingSystemSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredOperatingSystemSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.operatingSystemSerialized.clone(readOnly=False)
        assert clone != self.operatingSystemSerialized

        clone._uuid = self.operatingSystemSerialized.uuid
        clone._instantiationDatetime = self.operatingSystemSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.operatingSystemSerialized.lastModificationDatetime
        assert clone == self.operatingSystemSerialized
        assert self.operatingSystemSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.operatingSystemSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = OperatingSystemSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.operatingSystemSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.operatingSystemSerialized.to_dict()) == True
        assert target.checksum == self.operatingSystemSerialized.checksum
