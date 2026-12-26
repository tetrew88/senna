"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateEvent import *

class Test_systemComponentStateEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentStateEvent

            attribute:
                systemComponentStateEvent: class to test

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

    def build_systemComponentStateEvent(self, readOnly: bool = False):
        return SystemComponentStateEvent(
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
            eventType="systemComponentStateEvent",
            event="system component state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStateEvent",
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
            self.systemComponentStateEvent = self.build_systemComponentStateEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentStateEvent, SystemComponentStateEvent)
        assert isinstance(self.systemComponentStateEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentStateEvent, ClassStateEvent)
        assert isinstance(self.systemComponentStateEvent, ClassEvent)
        assert isinstance(self.systemComponentStateEvent, Event)
        assert isinstance(self.systemComponentStateEvent, MainClass)
        assert isinstance(self.systemComponentStateEvent, Exception)

        assert self.systemComponentStateEvent.id == 1
        assert self.systemComponentStateEvent.stateName == "readOnly"
        assert self.systemComponentStateEvent.oldState == "False"
        assert self.systemComponentStateEvent.newState == "True"
        assert self.systemComponentStateEvent.targetComponentName == "test component"
        assert self.systemComponentStateEvent.targetComponentType == "graphicCard"
        assert self.systemComponentStateEvent.targetSystemId == 7
        assert self.systemComponentStateEvent.targetId == 42
        assert self.systemComponentStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentStateEvent.targetClassName == "TestTarget"
        assert self.systemComponentStateEvent.targetClassId == 10
        assert self.systemComponentStateEvent.targetClassCode == 256
        assert self.systemComponentStateEvent.eventType == "systemComponentStateEvent"
        assert self.systemComponentStateEvent.event == "system component state event"
        assert self.systemComponentStateEvent.classType == "SystemComponentStateEvent"
        assert self.systemComponentStateEvent.className == "SystemComponentStateEvent"
        assert self.systemComponentStateEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentStateEvent = SystemComponentStateEvent()
        assert defaultSystemComponentStateEvent.id == 0
        assert defaultSystemComponentStateEvent.readOnly == True
        assert defaultSystemComponentStateEvent.stateName == ""
        assert defaultSystemComponentStateEvent.oldState == ""
        assert defaultSystemComponentStateEvent.newState == ""
        assert defaultSystemComponentStateEvent.targetComponentName == ""
        assert defaultSystemComponentStateEvent.targetComponentType == ""
        assert defaultSystemComponentStateEvent.targetSystemId == 0
        assert defaultSystemComponentStateEvent.targetId == 0
        assert defaultSystemComponentStateEvent.targetClassUuid == ""
        assert defaultSystemComponentStateEvent.targetClassName == ""
        assert defaultSystemComponentStateEvent.targetClassId == 0
        assert defaultSystemComponentStateEvent.targetClassCode == 0
        assert defaultSystemComponentStateEvent.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentStateEvent.event == "system component state event"
        assert defaultSystemComponentStateEvent.eventCode == 0
        assert defaultSystemComponentStateEvent.eventLevel == 0
        assert defaultSystemComponentStateEvent.classType == "SystemComponentStateEvent"
        assert defaultSystemComponentStateEvent.className == "SystemComponentStateEvent"
        assert defaultSystemComponentStateEvent.isConform == True

        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentStateEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentStateEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentStateEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentStateEvent

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemComponentStateEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentStateEvent.to_dict()
        createdSystemComponentStateEvent = SystemComponentStateEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentStateEvent, SystemComponentStateEvent)
        assert createdSystemComponentStateEvent == self.systemComponentStateEvent
        assert createdSystemComponentStateEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentStateEvent = SystemComponentStateEvent.__init_from_json__(self.systemComponentStateEvent.to_json())
        assert isinstance(createdSystemComponentStateEvent, SystemComponentStateEvent)
        assert createdSystemComponentStateEvent == self.systemComponentStateEvent

        with self.assertRaises(TypeError):
            SystemComponentStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentStateEvent = SystemComponentStateEvent.__init_from_bytes__(self.systemComponentStateEvent.to_bytes())
        assert isinstance(createdSystemComponentStateEvent, SystemComponentStateEvent)
        assert createdSystemComponentStateEvent == self.systemComponentStateEvent

        with self.assertRaises(TypeError):
            SystemComponentStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentStateEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentStateEvent, attributeName, newValue)
            assert getattr(self.systemComponentStateEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentStateEvent, attributeName, badValue)
            assert getattr(self.systemComponentStateEvent, attributeName) == newValue

            self.systemComponentStateEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentStateEvent, attributeName, newValue)
            self.systemComponentStateEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentStateEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentStateEvent, attributeName)
            setattr(self.systemComponentStateEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentStateEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentStateEvent.check_attributes_conformity() == False
            assert self.systemComponentStateEvent.isConform == False
            assert str(self.systemComponentStateEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentStateEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentStateEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentStateEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentStateEvent.set_target_from_instance(source) == True
        assert self.systemComponentStateEvent.targetId == 55
        assert self.systemComponentStateEvent.targetClassUuid == source.uuid
        assert self.systemComponentStateEvent.targetClassName == source.className
        assert self.systemComponentStateEvent.targetClassId == 12
        assert self.systemComponentStateEvent.targetClassCode == 0x120
        assert self.systemComponentStateEvent.targetComponentName == source.componentName
        assert self.systemComponentStateEvent.targetComponentType == source.componentType
        assert self.systemComponentStateEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStateEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentStateEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentStateEvent.set_target_from_instance(source) == False

        self.systemComponentStateEvent.lock()
        assert self.systemComponentStateEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentStateEvent.set_target_from_component(source) == True
        assert self.systemComponentStateEvent.targetId == 55
        assert self.systemComponentStateEvent.targetClassUuid == source.uuid
        assert self.systemComponentStateEvent.targetClassName == source.className
        assert self.systemComponentStateEvent.targetClassId == 12
        assert self.systemComponentStateEvent.targetClassCode == 0x120
        assert self.systemComponentStateEvent.targetComponentName == source.componentName
        assert self.systemComponentStateEvent.targetComponentType == source.componentType
        assert self.systemComponentStateEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStateEvent.set_target_from_component(badSource) == False
        assert self.systemComponentStateEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentStateEvent.set_target_from_component(source) == False

        self.systemComponentStateEvent.lock()
        assert self.systemComponentStateEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentStateEvent.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemComponentStateEvent.stateName == "isActive"
        assert self.systemComponentStateEvent.oldState == "old"
        assert self.systemComponentStateEvent.newState == "new"
        assert self.systemComponentStateEvent.targetComponentName == "new component"
        assert self.systemComponentStateEvent.targetComponentType == "soundCard"
        assert self.systemComponentStateEvent.targetSystemId == 8
        assert self.systemComponentStateEvent.targetId == 43
        assert self.systemComponentStateEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentStateEvent.targetClassName == "NewTarget"
        assert self.systemComponentStateEvent.targetClassId == 11
        assert self.systemComponentStateEvent.targetClassCode == 257
        assert self.systemComponentStateEvent.description == "updated"

        assert self.systemComponentStateEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentStateEvent.update("not_a_dict") == False
        assert self.systemComponentStateEvent.update({"readOnly": True}) == True
        assert self.systemComponentStateEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentStateEvent.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentStateEvent.checksum
        assert "checksum" not in self.systemComponentStateEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentStateEvent(readOnly=False)
        assert target.from_dict(self.systemComponentStateEvent.to_dict()) == True
        assert target == self.systemComponentStateEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentStateEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentStateEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentStateEvent)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemComponentStateEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentStateEvent.uuid == "restored-uuid"
        assert self.systemComponentStateEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentStateEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentStateEvent.checksum
        assert self.systemComponentStateEvent.restore_identity({}) == False
        assert self.systemComponentStateEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentStateEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentStateEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentStateEvent.clone()
            assert clone.uuid != self.systemComponentStateEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentStateEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentStateEvent = self.build_systemComponentStateEvent(readOnly=True)
        assert lockedSystemComponentStateEvent.unlock() == True
        assert lockedSystemComponentStateEvent.instanceVersion == 2
        assert lockedSystemComponentStateEvent.unlock() == False
        assert lockedSystemComponentStateEvent.instanceVersion == 2
