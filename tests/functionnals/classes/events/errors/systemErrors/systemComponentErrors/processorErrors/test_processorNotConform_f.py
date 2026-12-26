"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorNotConform import *

class Test_processorNotConform_f(unittest.TestCase):
    """
        functional testing class of the ProcessorNotConform

            attribute:
                processorNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorNotConform(self, readOnly: bool = False):
        return ProcessorNotConform(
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
            eventType="processorNotConform",
            event="processor not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorNotConform",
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
            self.processorNotConform = self.build_processorNotConform()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorNotConform.set_target_from_instance(source) == True
        assert self.processorNotConform.targetId == 55
        assert self.processorNotConform.targetClassUuid == source.uuid
        assert self.processorNotConform.targetComponentName == source.componentName
        assert self.processorNotConform.targetComponentType == source.componentType
        assert self.processorNotConform.targetSystemId == source.systemId
        assert self.processorNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorNotConform.treat() == True
        assert self.processorNotConform.processed == True
        assert self.processorNotConform.untreat() == True
        assert self.processorNotConform.processed == False

        assert self.processorNotConform.lock() == True
        assert self.processorNotConform.set_target_from_instance(source) == False
        assert self.processorNotConform.update({"targetId": 1}) == False
        assert self.processorNotConform.unlock() == True
        assert self.processorNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorNotConform
        except ProcessorNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorNotConform
        with self.assertRaises(ProcessorEvent):
            raise self.processorNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise self.processorNotConform
        with self.assertRaises(SystemComponentError):
            raise self.processorNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.processorNotConform
        with self.assertRaises(ClassNotConform):
            raise self.processorNotConform
        with self.assertRaises(ClassError):
            raise self.processorNotConform
        with self.assertRaises(ClassEvent):
            raise self.processorNotConform
        with self.assertRaises(Error):
            raise self.processorNotConform
        with self.assertRaises(Event):
            raise self.processorNotConform
        with self.assertRaises(Exception):
            raise self.processorNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.processorNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorNotConform.__init_from_bytes__(received.to_bytes())
                received = ProcessorNotConform.__init_from_json__(received.to_json())

        assert received == self.processorNotConform
        assert received.checksum == self.processorNotConform.checksum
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

        target = ProcessorNotConform(readOnly=False)
        assert target.from_bytes(self.processorNotConform.to_bytes()) == True
        assert target == self.processorNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorNotConform.to_dict()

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
            alteredProcessorNotConform = ProcessorNotConform(readOnly=False)
            assert alteredProcessorNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorNotConform.clone(readOnly=False)
        assert clone != self.processorNotConform

        clone._uuid = self.processorNotConform.uuid
        clone._instantiationDatetime = self.processorNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.processorNotConform.lastModificationDatetime
        assert clone == self.processorNotConform
        assert self.processorNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.processorNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorNotConform.to_dict()) == True
        assert target.checksum == self.processorNotConform.checksum
