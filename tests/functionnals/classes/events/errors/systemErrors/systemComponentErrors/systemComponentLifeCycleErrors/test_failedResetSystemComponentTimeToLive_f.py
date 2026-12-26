"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedResetSystemComponentTimeToLive import *

class Test_failedResetSystemComponentTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedResetSystemComponentTimeToLive

            attribute:
                failedResetSystemComponentTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedResetSystemComponentTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemComponentTimeToLive(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedResetSystemComponentTimeToLive",
            event="failed reset system component time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemComponentTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemComponentTimeToLive",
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
            self.failedResetSystemComponentTimeToLive = self.build_failedResetSystemComponentTimeToLive()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemComponentTimeToLive.targetId == 55
        assert self.failedResetSystemComponentTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemComponentTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemComponentTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemComponentTimeToLive.targetSystemId == source.systemId

        assert self.failedResetSystemComponentTimeToLive.treat() == True
        assert self.failedResetSystemComponentTimeToLive.processed == True
        assert self.failedResetSystemComponentTimeToLive.untreat() == True
        assert self.failedResetSystemComponentTimeToLive.processed == False

        assert self.failedResetSystemComponentTimeToLive.lock() == True
        assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(source) == False
        assert self.failedResetSystemComponentTimeToLive.update({"targetId": 1}) == False
        assert self.failedResetSystemComponentTimeToLive.unlock() == True
        assert self.failedResetSystemComponentTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedResetSystemComponentTimeToLive
        except FailedResetSystemComponentTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(Error):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(Event):
            raise self.failedResetSystemComponentTimeToLive
        with self.assertRaises(Exception):
            raise self.failedResetSystemComponentTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedResetSystemComponentTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedResetSystemComponentTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedResetSystemComponentTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedResetSystemComponentTimeToLive
        assert received.checksum == self.failedResetSystemComponentTimeToLive.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedResetSystemComponentTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedResetSystemComponentTimeToLive.to_bytes()) == True
        assert target == self.failedResetSystemComponentTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedResetSystemComponentTimeToLive.to_dict()

        for key, alteredValue in [
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedResetSystemComponentTimeToLive = FailedResetSystemComponentTimeToLive(readOnly=False)
            assert alteredFailedResetSystemComponentTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedResetSystemComponentTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedResetSystemComponentTimeToLive.clone(readOnly=False)
        assert clone != self.failedResetSystemComponentTimeToLive

        clone._uuid = self.failedResetSystemComponentTimeToLive.uuid
        clone._instantiationDatetime = self.failedResetSystemComponentTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedResetSystemComponentTimeToLive.lastModificationDatetime
        assert clone == self.failedResetSystemComponentTimeToLive
        assert self.failedResetSystemComponentTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedResetSystemComponentTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedResetSystemComponentTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedResetSystemComponentTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedResetSystemComponentTimeToLive.to_dict()) == True
        assert target.checksum == self.failedResetSystemComponentTimeToLive.checksum
