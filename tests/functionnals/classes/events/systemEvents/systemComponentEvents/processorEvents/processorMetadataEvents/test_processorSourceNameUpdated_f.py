"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorSourceNameUpdated import *

class Test_processorSourceNameUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorSourceNameUpdated

            attribute:
                processorSourceNameUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorSourceNameUpdated(self, readOnly: bool = False):
        return ProcessorSourceNameUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="processorSourceNameUpdated",
            event="processor source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSourceNameUpdated",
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
            self.processorSourceNameUpdated = self.build_processorSourceNameUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorSourceNameUpdated.set_target_from_instance(source) == True
        assert self.processorSourceNameUpdated.targetId == 55
        assert self.processorSourceNameUpdated.targetClassUuid == source.uuid
        assert self.processorSourceNameUpdated.targetComponentName == source.componentName
        assert self.processorSourceNameUpdated.targetComponentType == source.componentType
        assert self.processorSourceNameUpdated.targetSystemId == source.systemId
        assert self.processorSourceNameUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSourceNameUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorSourceNameUpdated.treat() == True
        assert self.processorSourceNameUpdated.processed == True
        assert self.processorSourceNameUpdated.untreat() == True
        assert self.processorSourceNameUpdated.processed == False

        assert self.processorSourceNameUpdated.lock() == True
        assert self.processorSourceNameUpdated.set_target_from_instance(source) == False
        assert self.processorSourceNameUpdated.update({"targetId": 1}) == False
        assert self.processorSourceNameUpdated.unlock() == True
        assert self.processorSourceNameUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorSourceNameUpdated
        except ProcessorSourceNameUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise self.processorSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorSourceNameUpdated
        with self.assertRaises(Event):
            raise self.processorSourceNameUpdated
        with self.assertRaises(Exception):
            raise self.processorSourceNameUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorSourceNameUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorSourceNameUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorSourceNameUpdated.__init_from_json__(received.to_json())

        assert received == self.processorSourceNameUpdated
        assert received.checksum == self.processorSourceNameUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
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

        target = ProcessorSourceNameUpdated(readOnly=False)
        assert target.from_bytes(self.processorSourceNameUpdated.to_bytes()) == True
        assert target == self.processorSourceNameUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorSourceNameUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
            alteredProcessorSourceNameUpdated = ProcessorSourceNameUpdated(readOnly=False)
            assert alteredProcessorSourceNameUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorSourceNameUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorSourceNameUpdated.clone(readOnly=False)
        assert clone != self.processorSourceNameUpdated

        clone._uuid = self.processorSourceNameUpdated.uuid
        clone._instantiationDatetime = self.processorSourceNameUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorSourceNameUpdated.lastModificationDatetime
        assert clone == self.processorSourceNameUpdated
        assert self.processorSourceNameUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorSourceNameUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorSourceNameUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorSourceNameUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorSourceNameUpdated.to_dict()) == True
        assert target.checksum == self.processorSourceNameUpdated.checksum
