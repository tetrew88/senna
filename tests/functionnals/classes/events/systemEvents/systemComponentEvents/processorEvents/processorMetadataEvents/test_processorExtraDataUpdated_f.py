"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorExtraDataUpdated import *

class Test_processorExtraDataUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorExtraDataUpdated

            attribute:
                processorExtraDataUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorExtraDataUpdated(self, readOnly: bool = False):
        return ProcessorExtraDataUpdated(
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
            eventType="processorExtraDataUpdated",
            event="processor extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorExtraDataUpdated",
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
            self.processorExtraDataUpdated = self.build_processorExtraDataUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorExtraDataUpdated.set_target_from_instance(source) == True
        assert self.processorExtraDataUpdated.targetId == 55
        assert self.processorExtraDataUpdated.targetClassUuid == source.uuid
        assert self.processorExtraDataUpdated.targetComponentName == source.componentName
        assert self.processorExtraDataUpdated.targetComponentType == source.componentType
        assert self.processorExtraDataUpdated.targetSystemId == source.systemId
        assert self.processorExtraDataUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExtraDataUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorExtraDataUpdated.treat() == True
        assert self.processorExtraDataUpdated.processed == True
        assert self.processorExtraDataUpdated.untreat() == True
        assert self.processorExtraDataUpdated.processed == False

        assert self.processorExtraDataUpdated.lock() == True
        assert self.processorExtraDataUpdated.set_target_from_instance(source) == False
        assert self.processorExtraDataUpdated.update({"targetId": 1}) == False
        assert self.processorExtraDataUpdated.unlock() == True
        assert self.processorExtraDataUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorExtraDataUpdated
        except ProcessorExtraDataUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise self.processorExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorExtraDataUpdated
        with self.assertRaises(Event):
            raise self.processorExtraDataUpdated
        with self.assertRaises(Exception):
            raise self.processorExtraDataUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorExtraDataUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorExtraDataUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorExtraDataUpdated.__init_from_json__(received.to_json())

        assert received == self.processorExtraDataUpdated
        assert received.checksum == self.processorExtraDataUpdated.checksum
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

        target = ProcessorExtraDataUpdated(readOnly=False)
        assert target.from_bytes(self.processorExtraDataUpdated.to_bytes()) == True
        assert target == self.processorExtraDataUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorExtraDataUpdated.to_dict()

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
            alteredProcessorExtraDataUpdated = ProcessorExtraDataUpdated(readOnly=False)
            assert alteredProcessorExtraDataUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorExtraDataUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorExtraDataUpdated.clone(readOnly=False)
        assert clone != self.processorExtraDataUpdated

        clone._uuid = self.processorExtraDataUpdated.uuid
        clone._instantiationDatetime = self.processorExtraDataUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorExtraDataUpdated.lastModificationDatetime
        assert clone == self.processorExtraDataUpdated
        assert self.processorExtraDataUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorExtraDataUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorExtraDataUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorExtraDataUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorExtraDataUpdated.to_dict()) == True
        assert target.checksum == self.processorExtraDataUpdated.checksum
