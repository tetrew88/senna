"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorAccessEvent import *

class Test_processorAccessEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorAccessEvent

            attribute:
                processorAccessEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorAccessEvent(self, readOnly: bool = False):
        return ProcessorAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="processorAccessEvent",
            event="processor access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAccessEvent",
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
            self.processorAccessEvent = self.build_processorAccessEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorAccessEvent.set_target_from_instance(source) == True
        assert self.processorAccessEvent.targetId == 55
        assert self.processorAccessEvent.targetClassUuid == source.uuid
        assert self.processorAccessEvent.targetComponentName == source.componentName
        assert self.processorAccessEvent.targetComponentType == source.componentType
        assert self.processorAccessEvent.targetSystemId == source.systemId
        assert self.processorAccessEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorAccessEvent.treat() == True
        assert self.processorAccessEvent.processed == True
        assert self.processorAccessEvent.untreat() == True
        assert self.processorAccessEvent.processed == False

        assert self.processorAccessEvent.lock() == True
        assert self.processorAccessEvent.set_target_from_instance(source) == False
        assert self.processorAccessEvent.update({"targetId": 1}) == False
        assert self.processorAccessEvent.unlock() == True
        assert self.processorAccessEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorAccessEvent
        except ProcessorAccessEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.processorAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise self.processorAccessEvent
        with self.assertRaises(ClassEvent):
            raise self.processorAccessEvent
        with self.assertRaises(Event):
            raise self.processorAccessEvent
        with self.assertRaises(Exception):
            raise self.processorAccessEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorAccessEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorAccessEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorAccessEvent.__init_from_json__(received.to_json())

        assert received == self.processorAccessEvent
        assert received.checksum == self.processorAccessEvent.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = ProcessorAccessEvent(readOnly=False)
        assert target.from_bytes(self.processorAccessEvent.to_bytes()) == True
        assert target == self.processorAccessEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorAccessEvent.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredProcessorAccessEvent = ProcessorAccessEvent(readOnly=False)
            assert alteredProcessorAccessEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorAccessEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorAccessEvent.clone(readOnly=False)
        assert clone != self.processorAccessEvent

        clone._uuid = self.processorAccessEvent.uuid
        clone._instantiationDatetime = self.processorAccessEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorAccessEvent.lastModificationDatetime
        assert clone == self.processorAccessEvent
        assert self.processorAccessEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorAccessEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorAccessEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorAccessEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorAccessEvent.to_dict()) == True
        assert target.checksum == self.processorAccessEvent.checksum
