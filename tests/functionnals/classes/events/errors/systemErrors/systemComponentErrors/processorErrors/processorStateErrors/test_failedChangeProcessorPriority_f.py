"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorPriority import *

class Test_failedChangeProcessorPriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessorPriority

            attribute:
                failedChangeProcessorPriority: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeProcessorPriority(self, readOnly: bool = False):
        return FailedChangeProcessorPriority(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedChangeProcessorPriority",
            event="failed change processor priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeProcessorPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeProcessorPriority",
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
            self.failedChangeProcessorPriority = self.build_failedChangeProcessorPriority()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeProcessorPriority.set_target_from_instance(source) == True
        assert self.failedChangeProcessorPriority.targetId == 55
        assert self.failedChangeProcessorPriority.targetClassUuid == source.uuid
        assert self.failedChangeProcessorPriority.targetComponentName == source.componentName
        assert self.failedChangeProcessorPriority.targetComponentType == source.componentType
        assert self.failedChangeProcessorPriority.targetSystemId == source.systemId
        assert self.failedChangeProcessorPriority.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorPriority.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedChangeProcessorPriority.treat() == True
        assert self.failedChangeProcessorPriority.processed == True
        assert self.failedChangeProcessorPriority.untreat() == True
        assert self.failedChangeProcessorPriority.processed == False

        assert self.failedChangeProcessorPriority.lock() == True
        assert self.failedChangeProcessorPriority.set_target_from_instance(source) == False
        assert self.failedChangeProcessorPriority.update({"targetId": 1}) == False
        assert self.failedChangeProcessorPriority.unlock() == True
        assert self.failedChangeProcessorPriority.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeProcessorPriority
        except FailedChangeProcessorPriority as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ProcessorError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ProcessorEvent):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ClassStateError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ClassError):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(ClassEvent):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(Error):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(Event):
            raise self.failedChangeProcessorPriority
        with self.assertRaises(Exception):
            raise self.failedChangeProcessorPriority

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeProcessorPriority

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeProcessorPriority.__init_from_bytes__(received.to_bytes())
                received = FailedChangeProcessorPriority.__init_from_json__(received.to_json())

        assert received == self.failedChangeProcessorPriority
        assert received.checksum == self.failedChangeProcessorPriority.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = FailedChangeProcessorPriority(readOnly=False)
        assert target.from_bytes(self.failedChangeProcessorPriority.to_bytes()) == True
        assert target == self.failedChangeProcessorPriority

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeProcessorPriority.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredFailedChangeProcessorPriority = FailedChangeProcessorPriority(readOnly=False)
            assert alteredFailedChangeProcessorPriority.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeProcessorPriority.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeProcessorPriority.clone(readOnly=False)
        assert clone != self.failedChangeProcessorPriority

        clone._uuid = self.failedChangeProcessorPriority.uuid
        clone._instantiationDatetime = self.failedChangeProcessorPriority.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeProcessorPriority.lastModificationDatetime
        assert clone == self.failedChangeProcessorPriority
        assert self.failedChangeProcessorPriority.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeProcessorPriority.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeProcessorPriority(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeProcessorPriority.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeProcessorPriority.to_dict()) == True
        assert target.checksum == self.failedChangeProcessorPriority.checksum
