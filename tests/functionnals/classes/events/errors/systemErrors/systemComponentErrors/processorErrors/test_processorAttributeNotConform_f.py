"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAttributeNotConform import *

class Test_processorAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the ProcessorAttributeNotConform

            attribute:
                processorAttributeNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorAttributeNotConform(self, readOnly: bool = False):
        return ProcessorAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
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
            eventType="processorAttributeNotConform",
            event="processor attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAttributeNotConform",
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
            self.processorAttributeNotConform = self.build_processorAttributeNotConform()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorAttributeNotConform.set_target_from_instance(source) == True
        assert self.processorAttributeNotConform.targetId == 55
        assert self.processorAttributeNotConform.targetClassUuid == source.uuid
        assert self.processorAttributeNotConform.targetComponentName == source.componentName
        assert self.processorAttributeNotConform.targetComponentType == source.componentType
        assert self.processorAttributeNotConform.targetSystemId == source.systemId
        assert self.processorAttributeNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAttributeNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorAttributeNotConform.treat() == True
        assert self.processorAttributeNotConform.processed == True
        assert self.processorAttributeNotConform.untreat() == True
        assert self.processorAttributeNotConform.processed == False

        assert self.processorAttributeNotConform.lock() == True
        assert self.processorAttributeNotConform.set_target_from_instance(source) == False
        assert self.processorAttributeNotConform.update({"targetId": 1}) == False
        assert self.processorAttributeNotConform.unlock() == True
        assert self.processorAttributeNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorAttributeNotConform
        except ProcessorAttributeNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorAttributeNotConform
        with self.assertRaises(ProcessorEvent):
            raise self.processorAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise self.processorAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise self.processorAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.processorAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise self.processorAttributeNotConform
        with self.assertRaises(ClassError):
            raise self.processorAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise self.processorAttributeNotConform
        with self.assertRaises(Error):
            raise self.processorAttributeNotConform
        with self.assertRaises(Event):
            raise self.processorAttributeNotConform
        with self.assertRaises(Exception):
            raise self.processorAttributeNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.processorAttributeNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorAttributeNotConform.__init_from_bytes__(received.to_bytes())
                received = ProcessorAttributeNotConform.__init_from_json__(received.to_json())

        assert received == self.processorAttributeNotConform
        assert received.checksum == self.processorAttributeNotConform.checksum
        assert received.attributeName == "description"
        assert received.expectedType == "str"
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

        target = ProcessorAttributeNotConform(readOnly=False)
        assert target.from_bytes(self.processorAttributeNotConform.to_bytes()) == True
        assert target == self.processorAttributeNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorAttributeNotConform.to_dict()

        for key, alteredValue in [
            ("attributeName", "tags"),
            ("expectedType", "list"),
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
            alteredProcessorAttributeNotConform = ProcessorAttributeNotConform(readOnly=False)
            assert alteredProcessorAttributeNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorAttributeNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorAttributeNotConform.clone(readOnly=False)
        assert clone != self.processorAttributeNotConform

        clone._uuid = self.processorAttributeNotConform.uuid
        clone._instantiationDatetime = self.processorAttributeNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.processorAttributeNotConform.lastModificationDatetime
        assert clone == self.processorAttributeNotConform
        assert self.processorAttributeNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.processorAttributeNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorAttributeNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorAttributeNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorAttributeNotConform.to_dict()) == True
        assert target.checksum == self.processorAttributeNotConform.checksum
