"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.processorTagsError import *

class Test_processorTagsError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTagsError

            attribute:
                processorTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTagsError(self, readOnly: bool = False):
        return ProcessorTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="processorTagsError",
            event="processor tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsError",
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
            self.processorTagsError = self.build_processorTagsError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTagsError.set_target_from_instance(source) == True
        assert self.processorTagsError.targetId == 55
        assert self.processorTagsError.targetClassUuid == source.uuid
        assert self.processorTagsError.targetComponentName == source.componentName
        assert self.processorTagsError.targetComponentType == source.componentType
        assert self.processorTagsError.targetSystemId == source.systemId
        assert self.processorTagsError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTagsError.treat() == True
        assert self.processorTagsError.processed == True
        assert self.processorTagsError.untreat() == True
        assert self.processorTagsError.processed == False

        assert self.processorTagsError.lock() == True
        assert self.processorTagsError.set_target_from_instance(source) == False
        assert self.processorTagsError.update({"targetId": 1}) == False
        assert self.processorTagsError.unlock() == True
        assert self.processorTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTagsError
        except ProcessorTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorTagsError
        with self.assertRaises(ProcessorEvent):
            raise self.processorTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise self.processorTagsError
        with self.assertRaises(SystemComponentError):
            raise self.processorTagsError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTagsError
        with self.assertRaises(ClassTagsError):
            raise self.processorTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.processorTagsError
        with self.assertRaises(ClassError):
            raise self.processorTagsError
        with self.assertRaises(ClassEvent):
            raise self.processorTagsError
        with self.assertRaises(Error):
            raise self.processorTagsError
        with self.assertRaises(Event):
            raise self.processorTagsError
        with self.assertRaises(Exception):
            raise self.processorTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.processorTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTagsError.__init_from_bytes__(received.to_bytes())
                received = ProcessorTagsError.__init_from_json__(received.to_json())

        assert received == self.processorTagsError
        assert received.checksum == self.processorTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = ProcessorTagsError(readOnly=False)
        assert target.from_bytes(self.processorTagsError.to_bytes()) == True
        assert target == self.processorTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredProcessorTagsError = ProcessorTagsError(readOnly=False)
            assert alteredProcessorTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTagsError.clone(readOnly=False)
        assert clone != self.processorTagsError

        clone._uuid = self.processorTagsError.uuid
        clone._instantiationDatetime = self.processorTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.processorTagsError.lastModificationDatetime
        assert clone == self.processorTagsError
        assert self.processorTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTagsError.to_dict()) == True
        assert target.checksum == self.processorTagsError.checksum
