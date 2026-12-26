"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedGetProcessorInformations import *

class Test_failedGetProcessorInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetProcessorInformations

            attribute:
                failedGetProcessorInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetProcessorInformations(self, readOnly: bool = False):
        return FailedGetProcessorInformations(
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
            eventType="failedGetProcessorInformations",
            event="failed get processor informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetProcessorInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetProcessorInformations",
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
            self.failedGetProcessorInformations = self.build_failedGetProcessorInformations()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetProcessorInformations.set_target_from_instance(source) == True
        assert self.failedGetProcessorInformations.targetId == 55
        assert self.failedGetProcessorInformations.targetClassUuid == source.uuid
        assert self.failedGetProcessorInformations.targetComponentName == source.componentName
        assert self.failedGetProcessorInformations.targetComponentType == source.componentType
        assert self.failedGetProcessorInformations.targetSystemId == source.systemId
        assert self.failedGetProcessorInformations.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedGetProcessorInformations.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedGetProcessorInformations.treat() == True
        assert self.failedGetProcessorInformations.processed == True
        assert self.failedGetProcessorInformations.untreat() == True
        assert self.failedGetProcessorInformations.processed == False

        assert self.failedGetProcessorInformations.lock() == True
        assert self.failedGetProcessorInformations.set_target_from_instance(source) == False
        assert self.failedGetProcessorInformations.update({"targetId": 1}) == False
        assert self.failedGetProcessorInformations.unlock() == True
        assert self.failedGetProcessorInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetProcessorInformations
        except FailedGetProcessorInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ProcessorError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ProcessorEvent):
            raise self.failedGetProcessorInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise self.failedGetProcessorInformations
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(SystemComponentError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(SystemComponentEvent):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ClassError):
            raise self.failedGetProcessorInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetProcessorInformations
        with self.assertRaises(Error):
            raise self.failedGetProcessorInformations
        with self.assertRaises(Event):
            raise self.failedGetProcessorInformations
        with self.assertRaises(Exception):
            raise self.failedGetProcessorInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetProcessorInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetProcessorInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetProcessorInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetProcessorInformations
        assert received.checksum == self.failedGetProcessorInformations.checksum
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

        target = FailedGetProcessorInformations(readOnly=False)
        assert target.from_bytes(self.failedGetProcessorInformations.to_bytes()) == True
        assert target == self.failedGetProcessorInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetProcessorInformations.to_dict()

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
            alteredFailedGetProcessorInformations = FailedGetProcessorInformations(readOnly=False)
            assert alteredFailedGetProcessorInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetProcessorInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetProcessorInformations.clone(readOnly=False)
        assert clone != self.failedGetProcessorInformations

        clone._uuid = self.failedGetProcessorInformations.uuid
        clone._instantiationDatetime = self.failedGetProcessorInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetProcessorInformations.lastModificationDatetime
        assert clone == self.failedGetProcessorInformations
        assert self.failedGetProcessorInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetProcessorInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetProcessorInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetProcessorInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetProcessorInformations.to_dict()) == True
        assert target.checksum == self.failedGetProcessorInformations.checksum
