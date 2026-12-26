"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentDisabled import *

class Test_systemComponentDisabled_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentDisabled

            attribute:
                systemComponentDisabled: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentDisabled(self, readOnly: bool = False):
        return SystemComponentDisabled(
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
            eventType="systemComponentDisabled",
            event="system component disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDisabled",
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
            self.systemComponentDisabled = self.build_systemComponentDisabled()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentDisabled.set_target_from_instance(source) == True
        assert self.systemComponentDisabled.targetId == 55
        assert self.systemComponentDisabled.targetClassUuid == source.uuid
        assert self.systemComponentDisabled.targetComponentName == source.componentName
        assert self.systemComponentDisabled.targetComponentType == source.componentType
        assert self.systemComponentDisabled.targetSystemId == source.systemId

        assert self.systemComponentDisabled.treat() == True
        assert self.systemComponentDisabled.processed == True
        assert self.systemComponentDisabled.untreat() == True
        assert self.systemComponentDisabled.processed == False

        assert self.systemComponentDisabled.lock() == True
        assert self.systemComponentDisabled.set_target_from_instance(source) == False
        assert self.systemComponentDisabled.update({"targetId": 1}) == False
        assert self.systemComponentDisabled.unlock() == True
        assert self.systemComponentDisabled.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentDisabled
        except SystemComponentDisabled as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemComponentDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemComponentDisabled
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentDisabled
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentDisabled
        with self.assertRaises(ClassEvent):
            raise self.systemComponentDisabled
        with self.assertRaises(Event):
            raise self.systemComponentDisabled
        with self.assertRaises(Exception):
            raise self.systemComponentDisabled

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentDisabled

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentDisabled.__init_from_bytes__(received.to_bytes())
                received = SystemComponentDisabled.__init_from_json__(received.to_json())

        assert received == self.systemComponentDisabled
        assert received.checksum == self.systemComponentDisabled.checksum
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

        target = SystemComponentDisabled(readOnly=False)
        assert target.from_bytes(self.systemComponentDisabled.to_bytes()) == True
        assert target == self.systemComponentDisabled

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentDisabled.to_dict()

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
            alteredSystemComponentDisabled = SystemComponentDisabled(readOnly=False)
            assert alteredSystemComponentDisabled.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentDisabled.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentDisabled.clone(readOnly=False)
        assert clone != self.systemComponentDisabled

        clone._uuid = self.systemComponentDisabled.uuid
        clone._instantiationDatetime = self.systemComponentDisabled.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentDisabled.lastModificationDatetime
        assert clone == self.systemComponentDisabled
        assert self.systemComponentDisabled.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentDisabled.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentDisabled(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentDisabled.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentDisabled.to_dict()) == True
        assert target.checksum == self.systemComponentDisabled.checksum
