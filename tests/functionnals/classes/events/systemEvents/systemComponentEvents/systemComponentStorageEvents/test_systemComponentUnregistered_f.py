"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentUnregistered import *

class Test_systemComponentUnregistered_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentUnregistered

            attribute:
                systemComponentUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentUnregistered(self, readOnly: bool = False):
        return SystemComponentUnregistered(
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
            eventType="systemComponentUnregistered",
            event="system component unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUnregistered",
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
            self.systemComponentUnregistered = self.build_systemComponentUnregistered()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentUnregistered.set_target_from_instance(source) == True
        assert self.systemComponentUnregistered.targetId == 55
        assert self.systemComponentUnregistered.targetClassUuid == source.uuid
        assert self.systemComponentUnregistered.targetComponentName == source.componentName
        assert self.systemComponentUnregistered.targetComponentType == source.componentType
        assert self.systemComponentUnregistered.targetSystemId == source.systemId

        assert self.systemComponentUnregistered.treat() == True
        assert self.systemComponentUnregistered.processed == True
        assert self.systemComponentUnregistered.untreat() == True
        assert self.systemComponentUnregistered.processed == False

        assert self.systemComponentUnregistered.lock() == True
        assert self.systemComponentUnregistered.set_target_from_instance(source) == False
        assert self.systemComponentUnregistered.update({"targetId": 1}) == False
        assert self.systemComponentUnregistered.unlock() == True
        assert self.systemComponentUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentUnregistered
        except SystemComponentUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStorageEvent):
            raise self.systemComponentUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.systemComponentUnregistered
        with self.assertRaises(ClassEvent):
            raise self.systemComponentUnregistered
        with self.assertRaises(Event):
            raise self.systemComponentUnregistered
        with self.assertRaises(Exception):
            raise self.systemComponentUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentUnregistered.__init_from_bytes__(received.to_bytes())
                received = SystemComponentUnregistered.__init_from_json__(received.to_json())

        assert received == self.systemComponentUnregistered
        assert received.checksum == self.systemComponentUnregistered.checksum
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

        target = SystemComponentUnregistered(readOnly=False)
        assert target.from_bytes(self.systemComponentUnregistered.to_bytes()) == True
        assert target == self.systemComponentUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentUnregistered.to_dict()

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
            alteredSystemComponentUnregistered = SystemComponentUnregistered(readOnly=False)
            assert alteredSystemComponentUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentUnregistered.clone(readOnly=False)
        assert clone != self.systemComponentUnregistered

        clone._uuid = self.systemComponentUnregistered.uuid
        clone._instantiationDatetime = self.systemComponentUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentUnregistered.lastModificationDatetime
        assert clone == self.systemComponentUnregistered
        assert self.systemComponentUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentUnregistered.to_dict()) == True
        assert target.checksum == self.systemComponentUnregistered.checksum
