"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessorTimeToLive import *

class Test_failedUpdateProcessorTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorTimeToLive

            attribute:
                failedUpdateProcessorTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateProcessorTimeToLive(self, readOnly: bool = False):
        return FailedUpdateProcessorTimeToLive(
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
            eventType="failedUpdateProcessorTimeToLive",
            event="failed update processor time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorTimeToLive",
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
            self.failedUpdateProcessorTimeToLive = self.build_failedUpdateProcessorTimeToLive()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorTimeToLive.targetId == 55
        assert self.failedUpdateProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUpdateProcessorTimeToLive.treat() == True
        assert self.failedUpdateProcessorTimeToLive.processed == True
        assert self.failedUpdateProcessorTimeToLive.untreat() == True
        assert self.failedUpdateProcessorTimeToLive.processed == False

        assert self.failedUpdateProcessorTimeToLive.lock() == True
        assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(source) == False
        assert self.failedUpdateProcessorTimeToLive.update({"targetId": 1}) == False
        assert self.failedUpdateProcessorTimeToLive.unlock() == True
        assert self.failedUpdateProcessorTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateProcessorTimeToLive
        except FailedUpdateProcessorTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorLifeCycleError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ProcessorError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ProcessorEvent):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(Error):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(Event):
            raise self.failedUpdateProcessorTimeToLive
        with self.assertRaises(Exception):
            raise self.failedUpdateProcessorTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateProcessorTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateProcessorTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateProcessorTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedUpdateProcessorTimeToLive
        assert received.checksum == self.failedUpdateProcessorTimeToLive.checksum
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

        target = FailedUpdateProcessorTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedUpdateProcessorTimeToLive.to_bytes()) == True
        assert target == self.failedUpdateProcessorTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateProcessorTimeToLive.to_dict()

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
            alteredFailedUpdateProcessorTimeToLive = FailedUpdateProcessorTimeToLive(readOnly=False)
            assert alteredFailedUpdateProcessorTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateProcessorTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateProcessorTimeToLive.clone(readOnly=False)
        assert clone != self.failedUpdateProcessorTimeToLive

        clone._uuid = self.failedUpdateProcessorTimeToLive.uuid
        clone._instantiationDatetime = self.failedUpdateProcessorTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateProcessorTimeToLive.lastModificationDatetime
        assert clone == self.failedUpdateProcessorTimeToLive
        assert self.failedUpdateProcessorTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateProcessorTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateProcessorTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateProcessorTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateProcessorTimeToLive.to_dict()) == True
        assert target.checksum == self.failedUpdateProcessorTimeToLive.checksum
