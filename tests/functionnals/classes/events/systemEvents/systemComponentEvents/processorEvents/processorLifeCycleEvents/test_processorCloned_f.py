"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCloned import *

class Test_processorCloned_f(unittest.TestCase):
    """
        functional testing class of the ProcessorCloned

            attribute:
                processorCloned: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorCloned(self, readOnly: bool = False):
        return ProcessorCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="processorCloned",
            event="processor cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorCloned",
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
            self.processorCloned = self.build_processorCloned()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorCloned.set_target_from_instance(source) == True
        assert self.processorCloned.targetId == 55
        assert self.processorCloned.targetClassUuid == source.uuid
        assert self.processorCloned.targetComponentName == source.componentName
        assert self.processorCloned.targetComponentType == source.componentType
        assert self.processorCloned.targetSystemId == source.systemId
        assert self.processorCloned.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorCloned.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorCloned.treat() == True
        assert self.processorCloned.processed == True
        assert self.processorCloned.untreat() == True
        assert self.processorCloned.processed == False

        assert self.processorCloned.lock() == True
        assert self.processorCloned.set_target_from_instance(source) == False
        assert self.processorCloned.update({"targetId": 1}) == False
        assert self.processorCloned.unlock() == True
        assert self.processorCloned.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorCloned
        except ProcessorCloned as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise self.processorCloned
        with self.assertRaises(ProcessorEvent):
            raise self.processorCloned
        with self.assertRaises(SystemComponentCloned):
            raise self.processorCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorCloned
        with self.assertRaises(SystemComponentEvent):
            raise self.processorCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorCloned
        with self.assertRaises(ClassEvent):
            raise self.processorCloned
        with self.assertRaises(Event):
            raise self.processorCloned
        with self.assertRaises(Exception):
            raise self.processorCloned

    def test_scenario_serialization_pipeline(self):
        received = self.processorCloned

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorCloned.__init_from_bytes__(received.to_bytes())
                received = ProcessorCloned.__init_from_json__(received.to_json())

        assert received == self.processorCloned
        assert received.checksum == self.processorCloned.checksum
        assert received.cloneId == 60
        assert received.cloneUuid == "test-clone-uuid"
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

        target = ProcessorCloned(readOnly=False)
        assert target.from_bytes(self.processorCloned.to_bytes()) == True
        assert target == self.processorCloned

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorCloned.to_dict()

        for key, alteredValue in [
            ("cloneId", 61),
            ("cloneUuid", "new-clone-uuid"),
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
            alteredProcessorCloned = ProcessorCloned(readOnly=False)
            assert alteredProcessorCloned.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorCloned.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorCloned.clone(readOnly=False)
        assert clone != self.processorCloned

        clone._uuid = self.processorCloned.uuid
        clone._instantiationDatetime = self.processorCloned.instantiationDatetime
        clone._lastModificationDatetime = self.processorCloned.lastModificationDatetime
        assert clone == self.processorCloned
        assert self.processorCloned.diff(clone) == {}

        clone.targetId = 88
        assert self.processorCloned.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorCloned(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorCloned.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorCloned.to_dict()) == True
        assert target.checksum == self.processorCloned.checksum
