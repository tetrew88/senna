"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedResetProcessorTimeToLive import *

class Test_failedResetProcessorTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetProcessorTimeToLive

            attribute:
                failedResetProcessorTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedResetProcessorTimeToLive(self, readOnly: bool = False):
        return FailedResetProcessorTimeToLive(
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
            eventType="failedResetProcessorTimeToLive",
            event="failed reset processor time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetProcessorTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetProcessorTimeToLive",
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
            self.failedResetProcessorTimeToLive = self.build_failedResetProcessorTimeToLive()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedResetProcessorTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetProcessorTimeToLive.targetId == 55
        assert self.failedResetProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedResetProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedResetProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedResetProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedResetProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedResetProcessorTimeToLive.treat() == True
        assert self.failedResetProcessorTimeToLive.processed == True
        assert self.failedResetProcessorTimeToLive.untreat() == True
        assert self.failedResetProcessorTimeToLive.processed == False

        assert self.failedResetProcessorTimeToLive.lock() == True
        assert self.failedResetProcessorTimeToLive.set_target_from_instance(source) == False
        assert self.failedResetProcessorTimeToLive.update({"targetId": 1}) == False
        assert self.failedResetProcessorTimeToLive.unlock() == True
        assert self.failedResetProcessorTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedResetProcessorTimeToLive
        except FailedResetProcessorTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ProcessorError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ProcessorEvent):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(Error):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(Event):
            raise self.failedResetProcessorTimeToLive
        with self.assertRaises(Exception):
            raise self.failedResetProcessorTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedResetProcessorTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedResetProcessorTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedResetProcessorTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedResetProcessorTimeToLive
        assert received.checksum == self.failedResetProcessorTimeToLive.checksum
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

        target = FailedResetProcessorTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedResetProcessorTimeToLive.to_bytes()) == True
        assert target == self.failedResetProcessorTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedResetProcessorTimeToLive.to_dict()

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
            alteredFailedResetProcessorTimeToLive = FailedResetProcessorTimeToLive(readOnly=False)
            assert alteredFailedResetProcessorTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedResetProcessorTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedResetProcessorTimeToLive.clone(readOnly=False)
        assert clone != self.failedResetProcessorTimeToLive

        clone._uuid = self.failedResetProcessorTimeToLive.uuid
        clone._instantiationDatetime = self.failedResetProcessorTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedResetProcessorTimeToLive.lastModificationDatetime
        assert clone == self.failedResetProcessorTimeToLive
        assert self.failedResetProcessorTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedResetProcessorTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedResetProcessorTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedResetProcessorTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedResetProcessorTimeToLive.to_dict()) == True
        assert target.checksum == self.failedResetProcessorTimeToLive.checksum
