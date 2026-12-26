"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorUpdated import *

class Test_processorUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorUpdated

            attribute:
                processorUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorUpdated(self, readOnly: bool = False):
        return ProcessorUpdated(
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
            eventType="processorUpdated",
            event="processor updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUpdated",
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
            self.processorUpdated = self.build_processorUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorUpdated.set_target_from_instance(source) == True
        assert self.processorUpdated.targetId == 55
        assert self.processorUpdated.targetClassUuid == source.uuid
        assert self.processorUpdated.targetComponentName == source.componentName
        assert self.processorUpdated.targetComponentType == source.componentType
        assert self.processorUpdated.targetSystemId == source.systemId
        assert self.processorUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorUpdated.treat() == True
        assert self.processorUpdated.processed == True
        assert self.processorUpdated.untreat() == True
        assert self.processorUpdated.processed == False

        assert self.processorUpdated.lock() == True
        assert self.processorUpdated.set_target_from_instance(source) == False
        assert self.processorUpdated.update({"targetId": 1}) == False
        assert self.processorUpdated.unlock() == True
        assert self.processorUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorUpdated
        except ProcessorUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise self.processorUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorUpdated
        with self.assertRaises(Event):
            raise self.processorUpdated
        with self.assertRaises(Exception):
            raise self.processorUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorUpdated.__init_from_json__(received.to_json())

        assert received == self.processorUpdated
        assert received.checksum == self.processorUpdated.checksum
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

        target = ProcessorUpdated(readOnly=False)
        assert target.from_bytes(self.processorUpdated.to_bytes()) == True
        assert target == self.processorUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorUpdated.to_dict()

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
            alteredProcessorUpdated = ProcessorUpdated(readOnly=False)
            assert alteredProcessorUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorUpdated.clone(readOnly=False)
        assert clone != self.processorUpdated

        clone._uuid = self.processorUpdated.uuid
        clone._instantiationDatetime = self.processorUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorUpdated.lastModificationDatetime
        assert clone == self.processorUpdated
        assert self.processorUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorUpdated.to_dict()) == True
        assert target.checksum == self.processorUpdated.checksum
