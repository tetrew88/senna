"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorStorageEvent import *

class Test_processorStorageEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorStorageEvent

            attribute:
                processorStorageEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorStorageEvent(self, readOnly: bool = False):
        return ProcessorStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorStorageEvent",
            event="processor storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStorageEvent",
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
            self.processorStorageEvent = self.build_processorStorageEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorStorageEvent.set_target_from_instance(source) == True
        assert self.processorStorageEvent.targetId == 55
        assert self.processorStorageEvent.targetClassUuid == source.uuid
        assert self.processorStorageEvent.targetComponentName == source.componentName
        assert self.processorStorageEvent.targetComponentType == source.componentType
        assert self.processorStorageEvent.targetSystemId == source.systemId
        assert self.processorStorageEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorStorageEvent.treat() == True
        assert self.processorStorageEvent.processed == True
        assert self.processorStorageEvent.untreat() == True
        assert self.processorStorageEvent.processed == False

        assert self.processorStorageEvent.lock() == True
        assert self.processorStorageEvent.set_target_from_instance(source) == False
        assert self.processorStorageEvent.update({"targetId": 1}) == False
        assert self.processorStorageEvent.unlock() == True
        assert self.processorStorageEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorStorageEvent
        except ProcessorStorageEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.processorStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise self.processorStorageEvent
        with self.assertRaises(ClassEvent):
            raise self.processorStorageEvent
        with self.assertRaises(Event):
            raise self.processorStorageEvent
        with self.assertRaises(Exception):
            raise self.processorStorageEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorStorageEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorStorageEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorStorageEvent.__init_from_json__(received.to_json())

        assert received == self.processorStorageEvent
        assert received.checksum == self.processorStorageEvent.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
        assert received.targetProcessorCurrentFrequency == 3600.0
        assert received.targetProcessorUsagePercentage == 12.5
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = ProcessorStorageEvent(readOnly=False)
        assert target.from_bytes(self.processorStorageEvent.to_bytes()) == True
        assert target == self.processorStorageEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorStorageEvent.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetProcessorCurrentFrequency", 4200.5),
            ("targetProcessorUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredProcessorStorageEvent = ProcessorStorageEvent(readOnly=False)
            assert alteredProcessorStorageEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorStorageEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorStorageEvent.clone(readOnly=False)
        assert clone != self.processorStorageEvent

        clone._uuid = self.processorStorageEvent.uuid
        clone._instantiationDatetime = self.processorStorageEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorStorageEvent.lastModificationDatetime
        assert clone == self.processorStorageEvent
        assert self.processorStorageEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorStorageEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorStorageEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorStorageEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorStorageEvent.to_dict()) == True
        assert target.checksum == self.processorStorageEvent.checksum
