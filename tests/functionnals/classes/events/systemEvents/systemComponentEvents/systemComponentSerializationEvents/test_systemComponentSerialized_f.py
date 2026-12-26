"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerialized import *

class Test_systemComponentSerialized_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentSerialized

            attribute:
                systemComponentSerialized: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentSerialized(self, readOnly: bool = False):
        return SystemComponentSerialized(
            id=1,
            serializationFormat="json",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentSerialized",
            event="system component serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerialized",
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
            self.systemComponentSerialized = self.build_systemComponentSerialized()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentSerialized.set_target_from_instance(source) == True
        assert self.systemComponentSerialized.targetId == 55
        assert self.systemComponentSerialized.targetClassUuid == source.uuid
        assert self.systemComponentSerialized.targetComponentName == source.componentName
        assert self.systemComponentSerialized.targetComponentType == source.componentType
        assert self.systemComponentSerialized.targetSystemId == source.systemId

        assert self.systemComponentSerialized.treat() == True
        assert self.systemComponentSerialized.processed == True
        assert self.systemComponentSerialized.untreat() == True
        assert self.systemComponentSerialized.processed == False

        assert self.systemComponentSerialized.lock() == True
        assert self.systemComponentSerialized.set_target_from_instance(source) == False
        assert self.systemComponentSerialized.update({"targetId": 1}) == False
        assert self.systemComponentSerialized.unlock() == True
        assert self.systemComponentSerialized.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentSerialized
        except SystemComponentSerialized as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentSerializationEvent):
            raise self.systemComponentSerialized
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemComponentSerialized
        with self.assertRaises(ClassEvent):
            raise self.systemComponentSerialized
        with self.assertRaises(Event):
            raise self.systemComponentSerialized
        with self.assertRaises(Exception):
            raise self.systemComponentSerialized

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentSerialized

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentSerialized.__init_from_bytes__(received.to_bytes())
                received = SystemComponentSerialized.__init_from_json__(received.to_json())

        assert received == self.systemComponentSerialized
        assert received.checksum == self.systemComponentSerialized.checksum
        assert received.serializationFormat == "json"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentSerialized(readOnly=False)
        assert target.from_bytes(self.systemComponentSerialized.to_bytes()) == True
        assert target == self.systemComponentSerialized

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentSerialized.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentSerialized = SystemComponentSerialized(readOnly=False)
            assert alteredSystemComponentSerialized.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentSerialized.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentSerialized.clone(readOnly=False)
        assert clone != self.systemComponentSerialized

        clone._uuid = self.systemComponentSerialized.uuid
        clone._instantiationDatetime = self.systemComponentSerialized.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentSerialized.lastModificationDatetime
        assert clone == self.systemComponentSerialized
        assert self.systemComponentSerialized.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentSerialized.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentSerialized(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentSerialized.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentSerialized.to_dict()) == True
        assert target.checksum == self.systemComponentSerialized.checksum
