"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagAdded import *

class Test_processorTagAdded_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTagAdded

            attribute:
                processorTagAdded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTagAdded(self, readOnly: bool = False):
        return ProcessorTagAdded(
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
            eventType="processorTagAdded",
            event="processor tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagAdded",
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
            self.processorTagAdded = self.build_processorTagAdded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTagAdded.set_target_from_instance(source) == True
        assert self.processorTagAdded.targetId == 55
        assert self.processorTagAdded.targetClassUuid == source.uuid
        assert self.processorTagAdded.targetComponentName == source.componentName
        assert self.processorTagAdded.targetComponentType == source.componentType
        assert self.processorTagAdded.targetSystemId == source.systemId
        assert self.processorTagAdded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagAdded.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTagAdded.treat() == True
        assert self.processorTagAdded.processed == True
        assert self.processorTagAdded.untreat() == True
        assert self.processorTagAdded.processed == False

        assert self.processorTagAdded.lock() == True
        assert self.processorTagAdded.set_target_from_instance(source) == False
        assert self.processorTagAdded.update({"targetId": 1}) == False
        assert self.processorTagAdded.unlock() == True
        assert self.processorTagAdded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTagAdded
        except ProcessorTagAdded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTagsEvent):
            raise self.processorTagAdded
        with self.assertRaises(ProcessorEvent):
            raise self.processorTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise self.processorTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.processorTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise self.processorTagAdded
        with self.assertRaises(ClassEvent):
            raise self.processorTagAdded
        with self.assertRaises(Event):
            raise self.processorTagAdded
        with self.assertRaises(Exception):
            raise self.processorTagAdded

    def test_scenario_serialization_pipeline(self):
        received = self.processorTagAdded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTagAdded.__init_from_bytes__(received.to_bytes())
                received = ProcessorTagAdded.__init_from_json__(received.to_json())

        assert received == self.processorTagAdded
        assert received.checksum == self.processorTagAdded.checksum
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

        target = ProcessorTagAdded(readOnly=False)
        assert target.from_bytes(self.processorTagAdded.to_bytes()) == True
        assert target == self.processorTagAdded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTagAdded.to_dict()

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
            alteredProcessorTagAdded = ProcessorTagAdded(readOnly=False)
            assert alteredProcessorTagAdded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTagAdded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTagAdded.clone(readOnly=False)
        assert clone != self.processorTagAdded

        clone._uuid = self.processorTagAdded.uuid
        clone._instantiationDatetime = self.processorTagAdded.instantiationDatetime
        clone._lastModificationDatetime = self.processorTagAdded.lastModificationDatetime
        assert clone == self.processorTagAdded
        assert self.processorTagAdded.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTagAdded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTagAdded(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTagAdded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTagAdded.to_dict()) == True
        assert target.checksum == self.processorTagAdded.checksum
