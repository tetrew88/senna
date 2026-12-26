"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedCheckProcessorConformity import *

class Test_failedCheckProcessorConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorConformity

            attribute:
                failedCheckProcessorConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckProcessorConformity(self, readOnly: bool = False):
        return FailedCheckProcessorConformity(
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
            eventType="failedCheckProcessorConformity",
            event="failed check processor conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorConformity",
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
            self.failedCheckProcessorConformity = self.build_failedCheckProcessorConformity()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckProcessorConformity.set_target_from_instance(source) == True
        assert self.failedCheckProcessorConformity.targetId == 55
        assert self.failedCheckProcessorConformity.targetClassUuid == source.uuid
        assert self.failedCheckProcessorConformity.targetComponentName == source.componentName
        assert self.failedCheckProcessorConformity.targetComponentType == source.componentType
        assert self.failedCheckProcessorConformity.targetSystemId == source.systemId
        assert self.failedCheckProcessorConformity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorConformity.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedCheckProcessorConformity.treat() == True
        assert self.failedCheckProcessorConformity.processed == True
        assert self.failedCheckProcessorConformity.untreat() == True
        assert self.failedCheckProcessorConformity.processed == False

        assert self.failedCheckProcessorConformity.lock() == True
        assert self.failedCheckProcessorConformity.set_target_from_instance(source) == False
        assert self.failedCheckProcessorConformity.update({"targetId": 1}) == False
        assert self.failedCheckProcessorConformity.unlock() == True
        assert self.failedCheckProcessorConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckProcessorConformity
        except FailedCheckProcessorConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ProcessorError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ProcessorEvent):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(SystemComponentStateError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(Error):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(Event):
            raise self.failedCheckProcessorConformity
        with self.assertRaises(Exception):
            raise self.failedCheckProcessorConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckProcessorConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckProcessorConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckProcessorConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckProcessorConformity
        assert received.checksum == self.failedCheckProcessorConformity.checksum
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

        target = FailedCheckProcessorConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckProcessorConformity.to_bytes()) == True
        assert target == self.failedCheckProcessorConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckProcessorConformity.to_dict()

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
            alteredFailedCheckProcessorConformity = FailedCheckProcessorConformity(readOnly=False)
            assert alteredFailedCheckProcessorConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckProcessorConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckProcessorConformity.clone(readOnly=False)
        assert clone != self.failedCheckProcessorConformity

        clone._uuid = self.failedCheckProcessorConformity.uuid
        clone._instantiationDatetime = self.failedCheckProcessorConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckProcessorConformity.lastModificationDatetime
        assert clone == self.failedCheckProcessorConformity
        assert self.failedCheckProcessorConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckProcessorConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckProcessorConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckProcessorConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckProcessorConformity.to_dict()) == True
        assert target.checksum == self.failedCheckProcessorConformity.checksum
