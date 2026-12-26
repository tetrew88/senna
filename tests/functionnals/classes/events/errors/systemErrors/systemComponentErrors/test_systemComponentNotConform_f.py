"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentNotConform import *

class Test_systemComponentNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentNotConform

            attribute:
                systemComponentNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentNotConform(self, readOnly: bool = False):
        return SystemComponentNotConform(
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
            eventType="systemComponentNotConform",
            event="system component not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentNotConform",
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
            self.systemComponentNotConform = self.build_systemComponentNotConform()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentNotConform.set_target_from_instance(source) == True
        assert self.systemComponentNotConform.targetId == 55
        assert self.systemComponentNotConform.targetClassUuid == source.uuid
        assert self.systemComponentNotConform.targetComponentName == source.componentName
        assert self.systemComponentNotConform.targetComponentType == source.componentType
        assert self.systemComponentNotConform.targetSystemId == source.systemId

        assert self.systemComponentNotConform.treat() == True
        assert self.systemComponentNotConform.processed == True
        assert self.systemComponentNotConform.untreat() == True
        assert self.systemComponentNotConform.processed == False

        assert self.systemComponentNotConform.lock() == True
        assert self.systemComponentNotConform.set_target_from_instance(source) == False
        assert self.systemComponentNotConform.update({"targetId": 1}) == False
        assert self.systemComponentNotConform.unlock() == True
        assert self.systemComponentNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentNotConform
        except SystemComponentNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentNotConform
        with self.assertRaises(ClassNotConform):
            raise self.systemComponentNotConform
        with self.assertRaises(ClassError):
            raise self.systemComponentNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemComponentNotConform
        with self.assertRaises(Error):
            raise self.systemComponentNotConform
        with self.assertRaises(Event):
            raise self.systemComponentNotConform
        with self.assertRaises(Exception):
            raise self.systemComponentNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemComponentNotConform.__init_from_json__(received.to_json())

        assert received == self.systemComponentNotConform
        assert received.checksum == self.systemComponentNotConform.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentNotConform(readOnly=False)
        assert target.from_bytes(self.systemComponentNotConform.to_bytes()) == True
        assert target == self.systemComponentNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentNotConform.to_dict()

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
            alteredSystemComponentNotConform = SystemComponentNotConform(readOnly=False)
            assert alteredSystemComponentNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentNotConform.clone(readOnly=False)
        assert clone != self.systemComponentNotConform

        clone._uuid = self.systemComponentNotConform.uuid
        clone._instantiationDatetime = self.systemComponentNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentNotConform.lastModificationDatetime
        assert clone == self.systemComponentNotConform
        assert self.systemComponentNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentNotConform.to_dict()) == True
        assert target.checksum == self.systemComponentNotConform.checksum
