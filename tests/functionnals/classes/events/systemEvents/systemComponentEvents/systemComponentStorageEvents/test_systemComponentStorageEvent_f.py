"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentStorageEvent import *

class Test_systemComponentStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentStorageEvent

            attribute:
                systemComponentStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentStorageEvent(self, readOnly: bool = False):
        return SystemComponentStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentStorageEvent",
            event="system component storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStorageEvent",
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
            self.systemComponentStorageEvent = self.build_systemComponentStorageEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentStorageEvent.set_target_from_instance(source) == True
        assert self.systemComponentStorageEvent.targetId == 55
        assert self.systemComponentStorageEvent.targetClassUuid == source.uuid
        assert self.systemComponentStorageEvent.targetComponentName == source.componentName
        assert self.systemComponentStorageEvent.targetComponentType == source.componentType
        assert self.systemComponentStorageEvent.targetSystemId == source.systemId

        assert self.systemComponentStorageEvent.treat() == True
        assert self.systemComponentStorageEvent.processed == True
        assert self.systemComponentStorageEvent.untreat() == True
        assert self.systemComponentStorageEvent.processed == False

        assert self.systemComponentStorageEvent.lock() == True
        assert self.systemComponentStorageEvent.set_target_from_instance(source) == False
        assert self.systemComponentStorageEvent.update({"targetId": 1}) == False
        assert self.systemComponentStorageEvent.unlock() == True
        assert self.systemComponentStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentStorageEvent
        except SystemComponentStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.systemComponentStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.systemComponentStorageEvent
        with self.assertRaises(Event):
            raise self.systemComponentStorageEvent
        with self.assertRaises(Exception):
            raise self.systemComponentStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentStorageEvent.__init_from_bytes__(received.to_bytes())
                received = SystemComponentStorageEvent.__init_from_json__(received.to_json())

        assert received == self.systemComponentStorageEvent
        assert received.checksum == self.systemComponentStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentStorageEvent(readOnly=False)
        assert target.from_bytes(self.systemComponentStorageEvent.to_bytes()) == True
        assert target == self.systemComponentStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentStorageEvent = SystemComponentStorageEvent(readOnly=False)
            assert alteredSystemComponentStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentStorageEvent.clone(readOnly=False)
        assert clone != self.systemComponentStorageEvent

        clone._uuid = self.systemComponentStorageEvent.uuid
        clone._instantiationDatetime = self.systemComponentStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentStorageEvent.lastModificationDatetime
        assert clone == self.systemComponentStorageEvent
        assert self.systemComponentStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentStorageEvent.to_dict()) == True
        assert target.checksum == self.systemComponentStorageEvent.checksum
