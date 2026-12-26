"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedCheckSystemComponentConformity import *

class Test_failedCheckSystemComponentConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentConformity

            attribute:
                failedCheckSystemComponentConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckSystemComponentConformity(self, readOnly: bool = False):
        return FailedCheckSystemComponentConformity(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemComponentConformity",
            event="failed check system component conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentConformity",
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
            self.failedCheckSystemComponentConformity = self.build_failedCheckSystemComponentConformity()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentConformity.targetId == 55
        assert self.failedCheckSystemComponentConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentConformity.targetSystemId == source.systemId

        assert self.failedCheckSystemComponentConformity.treat() == True
        assert self.failedCheckSystemComponentConformity.processed == True
        assert self.failedCheckSystemComponentConformity.untreat() == True
        assert self.failedCheckSystemComponentConformity.processed == False

        assert self.failedCheckSystemComponentConformity.lock() == True
        assert self.failedCheckSystemComponentConformity.set_target_from_instance(source) == False
        assert self.failedCheckSystemComponentConformity.update({"targetId": 1}) == False
        assert self.failedCheckSystemComponentConformity.unlock() == True
        assert self.failedCheckSystemComponentConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckSystemComponentConformity
        except FailedCheckSystemComponentConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(Error):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(Event):
            raise self.failedCheckSystemComponentConformity
        with self.assertRaises(Exception):
            raise self.failedCheckSystemComponentConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckSystemComponentConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckSystemComponentConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckSystemComponentConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckSystemComponentConformity
        assert received.checksum == self.failedCheckSystemComponentConformity.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCheckSystemComponentConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckSystemComponentConformity.to_bytes()) == True
        assert target == self.failedCheckSystemComponentConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckSystemComponentConformity.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCheckSystemComponentConformity = FailedCheckSystemComponentConformity(readOnly=False)
            assert alteredFailedCheckSystemComponentConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckSystemComponentConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckSystemComponentConformity.clone(readOnly=False)
        assert clone != self.failedCheckSystemComponentConformity

        clone._uuid = self.failedCheckSystemComponentConformity.uuid
        clone._instantiationDatetime = self.failedCheckSystemComponentConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckSystemComponentConformity.lastModificationDatetime
        assert clone == self.failedCheckSystemComponentConformity
        assert self.failedCheckSystemComponentConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckSystemComponentConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckSystemComponentConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckSystemComponentConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckSystemComponentConformity.to_dict()) == True
        assert target.checksum == self.failedCheckSystemComponentConformity.checksum
