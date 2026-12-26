"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagRemoved import *

class Test_processorTagRemoved_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTagRemoved

            attribute:
                processorTagRemoved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTagRemoved(self, readOnly: bool = False):
        return ProcessorTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="processorTagRemoved",
            event="processor tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagRemoved",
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
            self.processorTagRemoved = self.build_processorTagRemoved()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTagRemoved.set_target_from_instance(source) == True
        assert self.processorTagRemoved.targetId == 55
        assert self.processorTagRemoved.targetClassUuid == source.uuid
        assert self.processorTagRemoved.targetComponentName == source.componentName
        assert self.processorTagRemoved.targetComponentType == source.componentType
        assert self.processorTagRemoved.targetSystemId == source.systemId
        assert self.processorTagRemoved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagRemoved.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTagRemoved.treat() == True
        assert self.processorTagRemoved.processed == True
        assert self.processorTagRemoved.untreat() == True
        assert self.processorTagRemoved.processed == False

        assert self.processorTagRemoved.lock() == True
        assert self.processorTagRemoved.set_target_from_instance(source) == False
        assert self.processorTagRemoved.update({"targetId": 1}) == False
        assert self.processorTagRemoved.unlock() == True
        assert self.processorTagRemoved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTagRemoved
        except ProcessorTagRemoved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTagsEvent):
            raise self.processorTagRemoved
        with self.assertRaises(ProcessorEvent):
            raise self.processorTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise self.processorTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.processorTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise self.processorTagRemoved
        with self.assertRaises(ClassEvent):
            raise self.processorTagRemoved
        with self.assertRaises(Event):
            raise self.processorTagRemoved
        with self.assertRaises(Exception):
            raise self.processorTagRemoved

    def test_scenario_serialization_pipeline(self):
        received = self.processorTagRemoved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTagRemoved.__init_from_bytes__(received.to_bytes())
                received = ProcessorTagRemoved.__init_from_json__(received.to_json())

        assert received == self.processorTagRemoved
        assert received.checksum == self.processorTagRemoved.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = ProcessorTagRemoved(readOnly=False)
        assert target.from_bytes(self.processorTagRemoved.to_bytes()) == True
        assert target == self.processorTagRemoved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTagRemoved.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredProcessorTagRemoved = ProcessorTagRemoved(readOnly=False)
            assert alteredProcessorTagRemoved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTagRemoved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTagRemoved.clone(readOnly=False)
        assert clone != self.processorTagRemoved

        clone._uuid = self.processorTagRemoved.uuid
        clone._instantiationDatetime = self.processorTagRemoved.instantiationDatetime
        clone._lastModificationDatetime = self.processorTagRemoved.lastModificationDatetime
        assert clone == self.processorTagRemoved
        assert self.processorTagRemoved.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTagRemoved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTagRemoved(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTagRemoved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTagRemoved.to_dict()) == True
        assert target.checksum == self.processorTagRemoved.checksum
