"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedInspectProcessor import *

class Test_failedInspectProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedInspectProcessor

            attribute:
                failedInspectProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInspectProcessor(self, readOnly: bool = False):
        return FailedInspectProcessor(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedInspectProcessor",
            event="failed inspect processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectProcessor",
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
            self.failedInspectProcessor = self.build_failedInspectProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInspectProcessor.set_target_from_instance(source) == True
        assert self.failedInspectProcessor.targetId == 55
        assert self.failedInspectProcessor.targetClassUuid == source.uuid
        assert self.failedInspectProcessor.targetComponentName == source.componentName
        assert self.failedInspectProcessor.targetComponentType == source.componentType
        assert self.failedInspectProcessor.targetSystemId == source.systemId
        assert self.failedInspectProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInspectProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedInspectProcessor.treat() == True
        assert self.failedInspectProcessor.processed == True
        assert self.failedInspectProcessor.untreat() == True
        assert self.failedInspectProcessor.processed == False

        assert self.failedInspectProcessor.lock() == True
        assert self.failedInspectProcessor.set_target_from_instance(source) == False
        assert self.failedInspectProcessor.update({"targetId": 1}) == False
        assert self.failedInspectProcessor.unlock() == True
        assert self.failedInspectProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInspectProcessor
        except FailedInspectProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessError):
            raise self.failedInspectProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedInspectProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedInspectProcessor
        with self.assertRaises(FailedInspectSystemComponent):
            raise self.failedInspectProcessor
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedInspectProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedInspectProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInspectProcessor
        with self.assertRaises(ClassAccessError):
            raise self.failedInspectProcessor
        with self.assertRaises(ClassAccessEvent):
            raise self.failedInspectProcessor
        with self.assertRaises(ClassError):
            raise self.failedInspectProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedInspectProcessor
        with self.assertRaises(Error):
            raise self.failedInspectProcessor
        with self.assertRaises(Event):
            raise self.failedInspectProcessor
        with self.assertRaises(Exception):
            raise self.failedInspectProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedInspectProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInspectProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedInspectProcessor.__init_from_json__(received.to_json())

        assert received == self.failedInspectProcessor
        assert received.checksum == self.failedInspectProcessor.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = FailedInspectProcessor(readOnly=False)
        assert target.from_bytes(self.failedInspectProcessor.to_bytes()) == True
        assert target == self.failedInspectProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInspectProcessor.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredFailedInspectProcessor = FailedInspectProcessor(readOnly=False)
            assert alteredFailedInspectProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInspectProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInspectProcessor.clone(readOnly=False)
        assert clone != self.failedInspectProcessor

        clone._uuid = self.failedInspectProcessor.uuid
        clone._instantiationDatetime = self.failedInspectProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedInspectProcessor.lastModificationDatetime
        assert clone == self.failedInspectProcessor
        assert self.failedInspectProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInspectProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInspectProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInspectProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInspectProcessor.to_dict()) == True
        assert target.checksum == self.failedInspectProcessor.checksum
