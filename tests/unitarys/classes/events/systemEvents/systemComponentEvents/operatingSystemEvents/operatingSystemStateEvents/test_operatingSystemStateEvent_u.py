"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateEvent import *

class Test_operatingSystemStateEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemStateEvent

            attribute:
                operatingSystemStateEvent: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemStateEvent(self, readOnly: bool = False):
        return OperatingSystemStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemStateEvent",
            event="operating system state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStateEvent",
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
            self.operatingSystemStateEvent = self.build_operatingSystemStateEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemStateEvent, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemStateEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemStateEvent, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemStateEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemStateEvent, ClassStateEvent)
        assert isinstance(self.operatingSystemStateEvent, ClassEvent)
        assert isinstance(self.operatingSystemStateEvent, Event)
        assert isinstance(self.operatingSystemStateEvent, MainClass)
        assert isinstance(self.operatingSystemStateEvent, Exception)

        assert self.operatingSystemStateEvent.id == 1
        assert self.operatingSystemStateEvent.stateName == "readOnly"
        assert self.operatingSystemStateEvent.oldState == "False"
        assert self.operatingSystemStateEvent.newState == "True"
        assert self.operatingSystemStateEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemStateEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemStateEvent.targetComponentName == "test component"
        assert self.operatingSystemStateEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemStateEvent.targetSystemId == 7
        assert self.operatingSystemStateEvent.targetId == 42
        assert self.operatingSystemStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemStateEvent.targetClassName == "TestTarget"
        assert self.operatingSystemStateEvent.targetClassId == 10
        assert self.operatingSystemStateEvent.targetClassCode == 256
        assert self.operatingSystemStateEvent.eventType == "operatingSystemStateEvent"
        assert self.operatingSystemStateEvent.event == "operating system state event"
        assert self.operatingSystemStateEvent.classType == "OperatingSystemStateEvent"
        assert self.operatingSystemStateEvent.className == "OperatingSystemStateEvent"
        assert self.operatingSystemStateEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemStateEvent = OperatingSystemStateEvent()
        assert defaultOperatingSystemStateEvent.id == 0
        assert defaultOperatingSystemStateEvent.readOnly == True
        assert defaultOperatingSystemStateEvent.stateName == ""
        assert defaultOperatingSystemStateEvent.oldState == ""
        assert defaultOperatingSystemStateEvent.newState == ""
        assert defaultOperatingSystemStateEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemStateEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemStateEvent.targetComponentName == ""
        assert defaultOperatingSystemStateEvent.targetComponentType == ""
        assert defaultOperatingSystemStateEvent.targetSystemId == 0
        assert defaultOperatingSystemStateEvent.targetId == 0
        assert defaultOperatingSystemStateEvent.targetClassUuid == ""
        assert defaultOperatingSystemStateEvent.targetClassName == ""
        assert defaultOperatingSystemStateEvent.targetClassId == 0
        assert defaultOperatingSystemStateEvent.targetClassCode == 0
        assert defaultOperatingSystemStateEvent.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemStateEvent.event == "operating system state event"
        assert defaultOperatingSystemStateEvent.eventCode == 0
        assert defaultOperatingSystemStateEvent.eventLevel == 0
        assert defaultOperatingSystemStateEvent.classType == "OperatingSystemStateEvent"
        assert defaultOperatingSystemStateEvent.className == "OperatingSystemStateEvent"
        assert defaultOperatingSystemStateEvent.isConform == True

        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemStateEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemStateEvent

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                OperatingSystemStateEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemStateEvent.to_dict()
        createdOperatingSystemStateEvent = OperatingSystemStateEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemStateEvent, OperatingSystemStateEvent)
        assert createdOperatingSystemStateEvent == self.operatingSystemStateEvent
        assert createdOperatingSystemStateEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemStateEvent = OperatingSystemStateEvent.__init_from_json__(self.operatingSystemStateEvent.to_json())
        assert isinstance(createdOperatingSystemStateEvent, OperatingSystemStateEvent)
        assert createdOperatingSystemStateEvent == self.operatingSystemStateEvent

        with self.assertRaises(TypeError):
            OperatingSystemStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemStateEvent = OperatingSystemStateEvent.__init_from_bytes__(self.operatingSystemStateEvent.to_bytes())
        assert isinstance(createdOperatingSystemStateEvent, OperatingSystemStateEvent)
        assert createdOperatingSystemStateEvent == self.operatingSystemStateEvent

        with self.assertRaises(TypeError):
            OperatingSystemStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemStateEvent, attributeName, newValue)
            assert getattr(self.operatingSystemStateEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemStateEvent, attributeName, badValue)
            assert getattr(self.operatingSystemStateEvent, attributeName) == newValue

            self.operatingSystemStateEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemStateEvent, attributeName, newValue)
            self.operatingSystemStateEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemStateEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemStateEvent, attributeName)
            setattr(self.operatingSystemStateEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemStateEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemStateEvent.check_attributes_conformity() == False
            assert self.operatingSystemStateEvent.isConform == False
            assert str(self.operatingSystemStateEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemStateEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemStateEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemStateEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemStateEvent.set_target_from_instance(source) == True
        assert self.operatingSystemStateEvent.targetId == 55
        assert self.operatingSystemStateEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStateEvent.targetClassName == source.className
        assert self.operatingSystemStateEvent.targetClassId == 12
        assert self.operatingSystemStateEvent.targetClassCode == 0x120
        assert self.operatingSystemStateEvent.targetComponentName == source.componentName
        assert self.operatingSystemStateEvent.targetComponentType == source.componentType
        assert self.operatingSystemStateEvent.targetSystemId == source.systemId
        assert self.operatingSystemStateEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemStateEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateEvent.set_target_from_instance(source) == False

        self.operatingSystemStateEvent.lock()
        assert self.operatingSystemStateEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemStateEvent.set_target_from_component(source) == True
        assert self.operatingSystemStateEvent.targetId == 55
        assert self.operatingSystemStateEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStateEvent.targetClassName == source.className
        assert self.operatingSystemStateEvent.targetClassId == 12
        assert self.operatingSystemStateEvent.targetClassCode == 0x120
        assert self.operatingSystemStateEvent.targetComponentName == source.componentName
        assert self.operatingSystemStateEvent.targetComponentType == source.componentType
        assert self.operatingSystemStateEvent.targetSystemId == source.systemId
        assert self.operatingSystemStateEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemStateEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateEvent.set_target_from_component(source) == False

        self.operatingSystemStateEvent.lock()
        assert self.operatingSystemStateEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemStateEvent.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.operatingSystemStateEvent.stateName == "isActive"
        assert self.operatingSystemStateEvent.oldState == "old"
        assert self.operatingSystemStateEvent.newState == "new"
        assert self.operatingSystemStateEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemStateEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemStateEvent.targetComponentName == "new component"
        assert self.operatingSystemStateEvent.targetComponentType == "soundCard"
        assert self.operatingSystemStateEvent.targetSystemId == 8
        assert self.operatingSystemStateEvent.targetId == 43
        assert self.operatingSystemStateEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemStateEvent.targetClassName == "NewTarget"
        assert self.operatingSystemStateEvent.targetClassId == 11
        assert self.operatingSystemStateEvent.targetClassCode == 257
        assert self.operatingSystemStateEvent.description == "updated"

        assert self.operatingSystemStateEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemStateEvent.update("not_a_dict") == False
        assert self.operatingSystemStateEvent.update({"readOnly": True}) == True
        assert self.operatingSystemStateEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemStateEvent.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemStateEvent.checksum
        assert "checksum" not in self.operatingSystemStateEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemStateEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemStateEvent.to_dict()) == True
        assert target == self.operatingSystemStateEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemStateEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemStateEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemStateEvent)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.operatingSystemStateEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemStateEvent.uuid == "restored-uuid"
        assert self.operatingSystemStateEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemStateEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemStateEvent.checksum
        assert self.operatingSystemStateEvent.restore_identity({}) == False
        assert self.operatingSystemStateEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemStateEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemStateEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemStateEvent.clone()
            assert clone.uuid != self.operatingSystemStateEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemStateEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemStateEvent = self.build_operatingSystemStateEvent(readOnly=True)
        assert lockedOperatingSystemStateEvent.unlock() == True
        assert lockedOperatingSystemStateEvent.instanceVersion == 2
        assert lockedOperatingSystemStateEvent.unlock() == False
        assert lockedOperatingSystemStateEvent.instanceVersion == 2
