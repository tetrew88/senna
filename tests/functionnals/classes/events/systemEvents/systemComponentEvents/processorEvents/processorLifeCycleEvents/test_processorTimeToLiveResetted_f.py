"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveResetted import *

class Test_processorTimeToLiveResetted_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTimeToLiveResetted

            attribute:
                processorTimeToLiveResetted: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTimeToLiveResetted(self, readOnly: bool = False):
        return ProcessorTimeToLiveResetted(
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
            eventType="processorTimeToLiveResetted",
            event="processor time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTimeToLiveResetted",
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
            self.processorTimeToLiveResetted = self.build_processorTimeToLiveResetted()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.processorTimeToLiveResetted.targetId == 55
        assert self.processorTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.processorTimeToLiveResetted.targetComponentName == source.componentName
        assert self.processorTimeToLiveResetted.targetComponentType == source.componentType
        assert self.processorTimeToLiveResetted.targetSystemId == source.systemId
        assert self.processorTimeToLiveResetted.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveResetted.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTimeToLiveResetted.treat() == True
        assert self.processorTimeToLiveResetted.processed == True
        assert self.processorTimeToLiveResetted.untreat() == True
        assert self.processorTimeToLiveResetted.processed == False

        assert self.processorTimeToLiveResetted.lock() == True
        assert self.processorTimeToLiveResetted.set_target_from_instance(source) == False
        assert self.processorTimeToLiveResetted.update({"targetId": 1}) == False
        assert self.processorTimeToLiveResetted.unlock() == True
        assert self.processorTimeToLiveResetted.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTimeToLiveResetted
        except ProcessorTimeToLiveResetted as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTimeToLiveUpdated):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(ProcessorEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(Event):
            raise self.processorTimeToLiveResetted
        with self.assertRaises(Exception):
            raise self.processorTimeToLiveResetted

    def test_scenario_serialization_pipeline(self):
        received = self.processorTimeToLiveResetted

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTimeToLiveResetted.__init_from_bytes__(received.to_bytes())
                received = ProcessorTimeToLiveResetted.__init_from_json__(received.to_json())

        assert received == self.processorTimeToLiveResetted
        assert received.checksum == self.processorTimeToLiveResetted.checksum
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

        target = ProcessorTimeToLiveResetted(readOnly=False)
        assert target.from_bytes(self.processorTimeToLiveResetted.to_bytes()) == True
        assert target == self.processorTimeToLiveResetted

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTimeToLiveResetted.to_dict()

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
            alteredProcessorTimeToLiveResetted = ProcessorTimeToLiveResetted(readOnly=False)
            assert alteredProcessorTimeToLiveResetted.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTimeToLiveResetted.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTimeToLiveResetted.clone(readOnly=False)
        assert clone != self.processorTimeToLiveResetted

        clone._uuid = self.processorTimeToLiveResetted.uuid
        clone._instantiationDatetime = self.processorTimeToLiveResetted.instantiationDatetime
        clone._lastModificationDatetime = self.processorTimeToLiveResetted.lastModificationDatetime
        assert clone == self.processorTimeToLiveResetted
        assert self.processorTimeToLiveResetted.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTimeToLiveResetted.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTimeToLiveResetted(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTimeToLiveResetted.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTimeToLiveResetted.to_dict()) == True
        assert target.checksum == self.processorTimeToLiveResetted.checksum
