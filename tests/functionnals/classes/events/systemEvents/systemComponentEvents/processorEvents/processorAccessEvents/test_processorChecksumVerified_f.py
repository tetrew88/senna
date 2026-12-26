"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorChecksumVerified import *

class Test_processorChecksumVerified_f(unittest.TestCase):
    """
        functional testing class of the ProcessorChecksumVerified

            attribute:
                processorChecksumVerified: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorChecksumVerified(self, readOnly: bool = False):
        return ProcessorChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="processorChecksumVerified",
            event="processor checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorChecksumVerified",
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
            self.processorChecksumVerified = self.build_processorChecksumVerified()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorChecksumVerified.set_target_from_instance(source) == True
        assert self.processorChecksumVerified.targetId == 55
        assert self.processorChecksumVerified.targetClassUuid == source.uuid
        assert self.processorChecksumVerified.targetComponentName == source.componentName
        assert self.processorChecksumVerified.targetComponentType == source.componentType
        assert self.processorChecksumVerified.targetSystemId == source.systemId
        assert self.processorChecksumVerified.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorChecksumVerified.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorChecksumVerified.treat() == True
        assert self.processorChecksumVerified.processed == True
        assert self.processorChecksumVerified.untreat() == True
        assert self.processorChecksumVerified.processed == False

        assert self.processorChecksumVerified.lock() == True
        assert self.processorChecksumVerified.set_target_from_instance(source) == False
        assert self.processorChecksumVerified.update({"targetId": 1}) == False
        assert self.processorChecksumVerified.unlock() == True
        assert self.processorChecksumVerified.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorChecksumVerified
        except ProcessorChecksumVerified as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(ProcessorEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise self.processorChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(ClassEvent):
            raise self.processorChecksumVerified
        with self.assertRaises(Event):
            raise self.processorChecksumVerified
        with self.assertRaises(Exception):
            raise self.processorChecksumVerified

    def test_scenario_serialization_pipeline(self):
        received = self.processorChecksumVerified

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorChecksumVerified.__init_from_bytes__(received.to_bytes())
                received = ProcessorChecksumVerified.__init_from_json__(received.to_json())

        assert received == self.processorChecksumVerified
        assert received.checksum == self.processorChecksumVerified.checksum
        assert received.isValid == False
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

        target = ProcessorChecksumVerified(readOnly=False)
        assert target.from_bytes(self.processorChecksumVerified.to_bytes()) == True
        assert target == self.processorChecksumVerified

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorChecksumVerified.to_dict()

        for key, alteredValue in [
            ("isValid", True),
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
            alteredProcessorChecksumVerified = ProcessorChecksumVerified(readOnly=False)
            assert alteredProcessorChecksumVerified.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorChecksumVerified.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorChecksumVerified.clone(readOnly=False)
        assert clone != self.processorChecksumVerified

        clone._uuid = self.processorChecksumVerified.uuid
        clone._instantiationDatetime = self.processorChecksumVerified.instantiationDatetime
        clone._lastModificationDatetime = self.processorChecksumVerified.lastModificationDatetime
        assert clone == self.processorChecksumVerified
        assert self.processorChecksumVerified.diff(clone) == {}

        clone.targetId = 88
        assert self.processorChecksumVerified.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorChecksumVerified(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorChecksumVerified.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorChecksumVerified.to_dict()) == True
        assert target.checksum == self.processorChecksumVerified.checksum
