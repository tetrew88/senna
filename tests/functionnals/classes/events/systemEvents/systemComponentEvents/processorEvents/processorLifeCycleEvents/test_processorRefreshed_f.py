"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *

class Test_processorRefreshed_f(unittest.TestCase):
    """
        functional testing class of the ProcessorRefreshed

            attribute:
                processorRefreshed: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorRefreshed(self, readOnly: bool = False):
        return ProcessorRefreshed(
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
            eventType="processorRefreshed",
            event="processor refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRefreshed",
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
            self.processorRefreshed = self.build_processorRefreshed()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorRefreshed.set_target_from_instance(source) == True
        assert self.processorRefreshed.targetId == 55
        assert self.processorRefreshed.targetClassUuid == source.uuid
        assert self.processorRefreshed.targetComponentName == source.componentName
        assert self.processorRefreshed.targetComponentType == source.componentType
        assert self.processorRefreshed.targetSystemId == source.systemId
        assert self.processorRefreshed.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRefreshed.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorRefreshed.treat() == True
        assert self.processorRefreshed.processed == True
        assert self.processorRefreshed.untreat() == True
        assert self.processorRefreshed.processed == False

        assert self.processorRefreshed.lock() == True
        assert self.processorRefreshed.set_target_from_instance(source) == False
        assert self.processorRefreshed.update({"targetId": 1}) == False
        assert self.processorRefreshed.unlock() == True
        assert self.processorRefreshed.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorRefreshed
        except ProcessorRefreshed as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorRefreshed
        with self.assertRaises(ProcessorEvent):
            raise self.processorRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise self.processorRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise self.processorRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorRefreshed
        with self.assertRaises(ClassEvent):
            raise self.processorRefreshed
        with self.assertRaises(Event):
            raise self.processorRefreshed
        with self.assertRaises(Exception):
            raise self.processorRefreshed

    def test_scenario_serialization_pipeline(self):
        received = self.processorRefreshed

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorRefreshed.__init_from_bytes__(received.to_bytes())
                received = ProcessorRefreshed.__init_from_json__(received.to_json())

        assert received == self.processorRefreshed
        assert received.checksum == self.processorRefreshed.checksum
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

        target = ProcessorRefreshed(readOnly=False)
        assert target.from_bytes(self.processorRefreshed.to_bytes()) == True
        assert target == self.processorRefreshed

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorRefreshed.to_dict()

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
            alteredProcessorRefreshed = ProcessorRefreshed(readOnly=False)
            assert alteredProcessorRefreshed.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorRefreshed.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorRefreshed.clone(readOnly=False)
        assert clone != self.processorRefreshed

        clone._uuid = self.processorRefreshed.uuid
        clone._instantiationDatetime = self.processorRefreshed.instantiationDatetime
        clone._lastModificationDatetime = self.processorRefreshed.lastModificationDatetime
        assert clone == self.processorRefreshed
        assert self.processorRefreshed.diff(clone) == {}

        clone.targetId = 88
        assert self.processorRefreshed.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorRefreshed(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorRefreshed.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorRefreshed.to_dict()) == True
        assert target.checksum == self.processorRefreshed.checksum
