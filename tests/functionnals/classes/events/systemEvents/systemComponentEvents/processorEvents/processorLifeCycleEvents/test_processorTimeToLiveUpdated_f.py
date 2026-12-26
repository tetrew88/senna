"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveUpdated import *

class Test_processorTimeToLiveUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTimeToLiveUpdated

            attribute:
                processorTimeToLiveUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTimeToLiveUpdated(self, readOnly: bool = False):
        return ProcessorTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="processorTimeToLiveUpdated",
            event="processor time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTimeToLiveUpdated",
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
            self.processorTimeToLiveUpdated = self.build_processorTimeToLiveUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.processorTimeToLiveUpdated.targetId == 55
        assert self.processorTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.processorTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.processorTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.processorTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.processorTimeToLiveUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTimeToLiveUpdated.treat() == True
        assert self.processorTimeToLiveUpdated.processed == True
        assert self.processorTimeToLiveUpdated.untreat() == True
        assert self.processorTimeToLiveUpdated.processed == False

        assert self.processorTimeToLiveUpdated.lock() == True
        assert self.processorTimeToLiveUpdated.set_target_from_instance(source) == False
        assert self.processorTimeToLiveUpdated.update({"targetId": 1}) == False
        assert self.processorTimeToLiveUpdated.unlock() == True
        assert self.processorTimeToLiveUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTimeToLiveUpdated
        except ProcessorTimeToLiveUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(Event):
            raise self.processorTimeToLiveUpdated
        with self.assertRaises(Exception):
            raise self.processorTimeToLiveUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorTimeToLiveUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTimeToLiveUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorTimeToLiveUpdated.__init_from_json__(received.to_json())

        assert received == self.processorTimeToLiveUpdated
        assert received.checksum == self.processorTimeToLiveUpdated.checksum
        assert received.oldTimeToLive == 10
        assert received.newTimeToLive == 30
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

        target = ProcessorTimeToLiveUpdated(readOnly=False)
        assert target.from_bytes(self.processorTimeToLiveUpdated.to_bytes()) == True
        assert target == self.processorTimeToLiveUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTimeToLiveUpdated.to_dict()

        for key, alteredValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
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
            alteredProcessorTimeToLiveUpdated = ProcessorTimeToLiveUpdated(readOnly=False)
            assert alteredProcessorTimeToLiveUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTimeToLiveUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTimeToLiveUpdated.clone(readOnly=False)
        assert clone != self.processorTimeToLiveUpdated

        clone._uuid = self.processorTimeToLiveUpdated.uuid
        clone._instantiationDatetime = self.processorTimeToLiveUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorTimeToLiveUpdated.lastModificationDatetime
        assert clone == self.processorTimeToLiveUpdated
        assert self.processorTimeToLiveUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTimeToLiveUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTimeToLiveUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTimeToLiveUpdated.to_dict()) == True
        assert target.checksum == self.processorTimeToLiveUpdated.checksum
