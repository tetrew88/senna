"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAttributeNotConform import *

class Test_systemComponentAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentAttributeNotConform

            attribute:
                systemComponentAttributeNotConform: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentAttributeNotConform(self, readOnly: bool = False):
        return SystemComponentAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAttributeNotConform",
            event="system component attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAttributeNotConform",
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
            self.systemComponentAttributeNotConform = self.build_systemComponentAttributeNotConform()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemComponentAttributeNotConform.targetId == 55
        assert self.systemComponentAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemComponentAttributeNotConform.targetComponentName == source.componentName
        assert self.systemComponentAttributeNotConform.targetComponentType == source.componentType
        assert self.systemComponentAttributeNotConform.targetSystemId == source.systemId

        assert self.systemComponentAttributeNotConform.treat() == True
        assert self.systemComponentAttributeNotConform.processed == True
        assert self.systemComponentAttributeNotConform.untreat() == True
        assert self.systemComponentAttributeNotConform.processed == False

        assert self.systemComponentAttributeNotConform.lock() == True
        assert self.systemComponentAttributeNotConform.set_target_from_instance(source) == False
        assert self.systemComponentAttributeNotConform.update({"targetId": 1}) == False
        assert self.systemComponentAttributeNotConform.unlock() == True
        assert self.systemComponentAttributeNotConform.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentAttributeNotConform
        except SystemComponentAttributeNotConform as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(ClassError):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(Error):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(Event):
            raise self.systemComponentAttributeNotConform
        with self.assertRaises(Exception):
            raise self.systemComponentAttributeNotConform

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentAttributeNotConform

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentAttributeNotConform.__init_from_bytes__(received.to_bytes())
                received = SystemComponentAttributeNotConform.__init_from_json__(received.to_json())

        assert received == self.systemComponentAttributeNotConform
        assert received.checksum == self.systemComponentAttributeNotConform.checksum
        assert received.attributeName == "description"
        assert received.expectedType == "str"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentAttributeNotConform(readOnly=False)
        assert target.from_bytes(self.systemComponentAttributeNotConform.to_bytes()) == True
        assert target == self.systemComponentAttributeNotConform

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentAttributeNotConform.to_dict()

        for key, alteredValue in [
            ("attributeName", "tags"),
            ("expectedType", "list"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentAttributeNotConform = SystemComponentAttributeNotConform(readOnly=False)
            assert alteredSystemComponentAttributeNotConform.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentAttributeNotConform.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentAttributeNotConform.clone(readOnly=False)
        assert clone != self.systemComponentAttributeNotConform

        clone._uuid = self.systemComponentAttributeNotConform.uuid
        clone._instantiationDatetime = self.systemComponentAttributeNotConform.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentAttributeNotConform.lastModificationDatetime
        assert clone == self.systemComponentAttributeNotConform
        assert self.systemComponentAttributeNotConform.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentAttributeNotConform.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentAttributeNotConform(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentAttributeNotConform.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentAttributeNotConform.to_dict()) == True
        assert target.checksum == self.systemComponentAttributeNotConform.checksum
