"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentConformityChecked import *

class Test_systemComponentConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentConformityChecked

            attribute:
                systemComponentConformityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentConformityChecked(self, readOnly: bool = False):
        return SystemComponentConformityChecked(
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
            eventType="systemComponentConformityChecked",
            event="system component conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentConformityChecked",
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
            self.systemComponentConformityChecked = self.build_systemComponentConformityChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentConformityChecked.set_target_from_instance(source) == True
        assert self.systemComponentConformityChecked.targetId == 55
        assert self.systemComponentConformityChecked.targetClassUuid == source.uuid
        assert self.systemComponentConformityChecked.targetComponentName == source.componentName
        assert self.systemComponentConformityChecked.targetComponentType == source.componentType
        assert self.systemComponentConformityChecked.targetSystemId == source.systemId

        assert self.systemComponentConformityChecked.treat() == True
        assert self.systemComponentConformityChecked.processed == True
        assert self.systemComponentConformityChecked.untreat() == True
        assert self.systemComponentConformityChecked.processed == False

        assert self.systemComponentConformityChecked.lock() == True
        assert self.systemComponentConformityChecked.set_target_from_instance(source) == False
        assert self.systemComponentConformityChecked.update({"targetId": 1}) == False
        assert self.systemComponentConformityChecked.unlock() == True
        assert self.systemComponentConformityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentConformityChecked
        except SystemComponentConformityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemComponentConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemComponentConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentConformityChecked
        with self.assertRaises(ClassEvent):
            raise self.systemComponentConformityChecked
        with self.assertRaises(Event):
            raise self.systemComponentConformityChecked
        with self.assertRaises(Exception):
            raise self.systemComponentConformityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentConformityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentConformityChecked.__init_from_bytes__(received.to_bytes())
                received = SystemComponentConformityChecked.__init_from_json__(received.to_json())

        assert received == self.systemComponentConformityChecked
        assert received.checksum == self.systemComponentConformityChecked.checksum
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

        target = SystemComponentConformityChecked(readOnly=False)
        assert target.from_bytes(self.systemComponentConformityChecked.to_bytes()) == True
        assert target == self.systemComponentConformityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentConformityChecked.to_dict()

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
            alteredSystemComponentConformityChecked = SystemComponentConformityChecked(readOnly=False)
            assert alteredSystemComponentConformityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentConformityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentConformityChecked.clone(readOnly=False)
        assert clone != self.systemComponentConformityChecked

        clone._uuid = self.systemComponentConformityChecked.uuid
        clone._instantiationDatetime = self.systemComponentConformityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentConformityChecked.lastModificationDatetime
        assert clone == self.systemComponentConformityChecked
        assert self.systemComponentConformityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentConformityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentConformityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentConformityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentConformityChecked.to_dict()) == True
        assert target.checksum == self.systemComponentConformityChecked.checksum
