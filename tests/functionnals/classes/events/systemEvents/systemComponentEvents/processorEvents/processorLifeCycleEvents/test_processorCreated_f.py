"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCreated import *

class Test_processorCreated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorCreated

            attribute:
                processorCreated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorCreated(self, readOnly: bool = False):
        return ProcessorCreated(
            id=1,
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
            eventType="processorCreated",
            event="processor created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorCreated",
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
            self.processorCreated = self.build_processorCreated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorCreated.set_target_from_instance(source) == True
        assert self.processorCreated.targetId == 55
        assert self.processorCreated.targetClassUuid == source.uuid
        assert self.processorCreated.targetComponentName == source.componentName
        assert self.processorCreated.targetComponentType == source.componentType
        assert self.processorCreated.targetSystemId == source.systemId
        assert self.processorCreated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorCreated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorCreated.treat() == True
        assert self.processorCreated.processed == True
        assert self.processorCreated.untreat() == True
        assert self.processorCreated.processed == False

        assert self.processorCreated.lock() == True
        assert self.processorCreated.set_target_from_instance(source) == False
        assert self.processorCreated.update({"targetId": 1}) == False
        assert self.processorCreated.unlock() == True
        assert self.processorCreated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorCreated
        except ProcessorCreated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorCreated
        with self.assertRaises(ProcessorEvent):
            raise self.processorCreated
        with self.assertRaises(SystemComponentCreated):
            raise self.processorCreated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorCreated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorCreated
        with self.assertRaises(ClassEvent):
            raise self.processorCreated
        with self.assertRaises(Event):
            raise self.processorCreated
        with self.assertRaises(Exception):
            raise self.processorCreated

    def test_scenario_serialization_pipeline(self):
        received = self.processorCreated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorCreated.__init_from_bytes__(received.to_bytes())
                received = ProcessorCreated.__init_from_json__(received.to_json())

        assert received == self.processorCreated
        assert received.checksum == self.processorCreated.checksum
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

        target = ProcessorCreated(readOnly=False)
        assert target.from_bytes(self.processorCreated.to_bytes()) == True
        assert target == self.processorCreated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorCreated.to_dict()

        for key, alteredValue in [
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
            alteredProcessorCreated = ProcessorCreated(readOnly=False)
            assert alteredProcessorCreated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorCreated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorCreated.clone(readOnly=False)
        assert clone != self.processorCreated

        clone._uuid = self.processorCreated.uuid
        clone._instantiationDatetime = self.processorCreated.instantiationDatetime
        clone._lastModificationDatetime = self.processorCreated.lastModificationDatetime
        assert clone == self.processorCreated
        assert self.processorCreated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorCreated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorCreated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorCreated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorCreated.to_dict()) == True
        assert target.checksum == self.processorCreated.checksum
