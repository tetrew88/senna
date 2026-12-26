"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemStorageEvent import *

class Test_systemStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the SystemStorageEvent

            attribute:
                systemStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemStorageEvent(self, readOnly: bool = False):
        return SystemStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemStorageEvent",
            event="system storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStorageEvent",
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
            self.systemStorageEvent = self.build_systemStorageEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemStorageEvent.set_target_from_instance(source) == True
        assert self.systemStorageEvent.targetId == 55
        assert self.systemStorageEvent.targetClassUuid == source.uuid
        assert self.systemStorageEvent.targetSystemName == source.systemName
        assert self.systemStorageEvent.targetSystemMachine == source.systemMachine
        assert self.systemStorageEvent.targetSystemComponentCount == 1

        assert self.systemStorageEvent.treat() == True
        assert self.systemStorageEvent.processed == True
        assert self.systemStorageEvent.untreat() == True
        assert self.systemStorageEvent.processed == False

        assert self.systemStorageEvent.lock() == True
        assert self.systemStorageEvent.set_target_from_instance(source) == False
        assert self.systemStorageEvent.update({"targetId": 1}) == False
        assert self.systemStorageEvent.unlock() == True
        assert self.systemStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemStorageEvent
        except SystemStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemEvent):
            raise self.systemStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.systemStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.systemStorageEvent
        with self.assertRaises(Event):
            raise self.systemStorageEvent
        with self.assertRaises(Exception):
            raise self.systemStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.systemStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemStorageEvent.__init_from_bytes__(received.to_bytes())
                received = SystemStorageEvent.__init_from_json__(received.to_json())

        assert received == self.systemStorageEvent
        assert received.checksum == self.systemStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemStorageEvent(readOnly=False)
        assert target.from_bytes(self.systemStorageEvent.to_bytes()) == True
        assert target == self.systemStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemStorageEvent = SystemStorageEvent(readOnly=False)
            assert alteredSystemStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemStorageEvent.clone(readOnly=False)
        assert clone != self.systemStorageEvent

        clone._uuid = self.systemStorageEvent.uuid
        clone._instantiationDatetime = self.systemStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.systemStorageEvent.lastModificationDatetime
        assert clone == self.systemStorageEvent
        assert self.systemStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.systemStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemStorageEvent.to_dict()) == True
        assert target.checksum == self.systemStorageEvent.checksum
