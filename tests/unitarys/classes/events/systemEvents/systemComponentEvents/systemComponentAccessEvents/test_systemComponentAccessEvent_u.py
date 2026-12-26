"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *

class Test_systemComponentAccessEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentAccessEvent

            attribute:
                systemComponentAccessEvent: class to test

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

    def build_systemComponentAccessEvent(self, readOnly: bool = False):
        return SystemComponentAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAccessEvent",
            event="system component access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessEvent",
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
            self.systemComponentAccessEvent = self.build_systemComponentAccessEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAccessEvent, SystemComponentAccessEvent)
        assert isinstance(self.systemComponentAccessEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentAccessEvent, ClassAccessEvent)
        assert isinstance(self.systemComponentAccessEvent, ClassEvent)
        assert isinstance(self.systemComponentAccessEvent, Event)
        assert isinstance(self.systemComponentAccessEvent, MainClass)
        assert isinstance(self.systemComponentAccessEvent, Exception)

        assert self.systemComponentAccessEvent.id == 1
        assert self.systemComponentAccessEvent.accessorName == "test user"
        assert self.systemComponentAccessEvent.accessType == "read"
        assert self.systemComponentAccessEvent.targetComponentName == "test component"
        assert self.systemComponentAccessEvent.targetComponentType == "graphicCard"
        assert self.systemComponentAccessEvent.targetSystemId == 7
        assert self.systemComponentAccessEvent.targetId == 42
        assert self.systemComponentAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAccessEvent.targetClassName == "TestTarget"
        assert self.systemComponentAccessEvent.targetClassId == 10
        assert self.systemComponentAccessEvent.targetClassCode == 256
        assert self.systemComponentAccessEvent.eventType == "systemComponentAccessEvent"
        assert self.systemComponentAccessEvent.event == "system component access event"
        assert self.systemComponentAccessEvent.classType == "SystemComponentAccessEvent"
        assert self.systemComponentAccessEvent.className == "SystemComponentAccessEvent"
        assert self.systemComponentAccessEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentAccessEvent = SystemComponentAccessEvent()
        assert defaultSystemComponentAccessEvent.id == 0
        assert defaultSystemComponentAccessEvent.readOnly == True
        assert defaultSystemComponentAccessEvent.accessorName == ""
        assert defaultSystemComponentAccessEvent.accessType == "read"
        assert defaultSystemComponentAccessEvent.targetComponentName == ""
        assert defaultSystemComponentAccessEvent.targetComponentType == ""
        assert defaultSystemComponentAccessEvent.targetSystemId == 0
        assert defaultSystemComponentAccessEvent.targetId == 0
        assert defaultSystemComponentAccessEvent.targetClassUuid == ""
        assert defaultSystemComponentAccessEvent.targetClassName == ""
        assert defaultSystemComponentAccessEvent.targetClassId == 0
        assert defaultSystemComponentAccessEvent.targetClassCode == 0
        assert defaultSystemComponentAccessEvent.eventType == "systemComponentAccessEvent"
        assert defaultSystemComponentAccessEvent.event == "system component access event"
        assert defaultSystemComponentAccessEvent.eventCode == 0
        assert defaultSystemComponentAccessEvent.eventLevel == 0
        assert defaultSystemComponentAccessEvent.classType == "SystemComponentAccessEvent"
        assert defaultSystemComponentAccessEvent.className == "SystemComponentAccessEvent"
        assert defaultSystemComponentAccessEvent.isConform == True

        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultSystemComponentAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemComponentAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAccessEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentAccessEvent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                SystemComponentAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAccessEvent.to_dict()
        createdSystemComponentAccessEvent = SystemComponentAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAccessEvent, SystemComponentAccessEvent)
        assert createdSystemComponentAccessEvent == self.systemComponentAccessEvent
        assert createdSystemComponentAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAccessEvent = SystemComponentAccessEvent.__init_from_json__(self.systemComponentAccessEvent.to_json())
        assert isinstance(createdSystemComponentAccessEvent, SystemComponentAccessEvent)
        assert createdSystemComponentAccessEvent == self.systemComponentAccessEvent

        with self.assertRaises(TypeError):
            SystemComponentAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAccessEvent = SystemComponentAccessEvent.__init_from_bytes__(self.systemComponentAccessEvent.to_bytes())
        assert isinstance(createdSystemComponentAccessEvent, SystemComponentAccessEvent)
        assert createdSystemComponentAccessEvent == self.systemComponentAccessEvent

        with self.assertRaises(TypeError):
            SystemComponentAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentAccessEvent, attributeName, newValue)
            assert getattr(self.systemComponentAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAccessEvent, attributeName, badValue)
            assert getattr(self.systemComponentAccessEvent, attributeName) == newValue

            self.systemComponentAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAccessEvent, attributeName, newValue)
            self.systemComponentAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAccessEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentAccessEvent, attributeName)
            setattr(self.systemComponentAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAccessEvent.check_attributes_conformity() == False
            assert self.systemComponentAccessEvent.isConform == False
            assert str(self.systemComponentAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAccessEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAccessEvent.set_target_from_instance(source) == True
        assert self.systemComponentAccessEvent.targetId == 55
        assert self.systemComponentAccessEvent.targetClassUuid == source.uuid
        assert self.systemComponentAccessEvent.targetClassName == source.className
        assert self.systemComponentAccessEvent.targetClassId == 12
        assert self.systemComponentAccessEvent.targetClassCode == 0x120
        assert self.systemComponentAccessEvent.targetComponentName == source.componentName
        assert self.systemComponentAccessEvent.targetComponentType == source.componentType
        assert self.systemComponentAccessEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentAccessEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessEvent.set_target_from_instance(source) == False

        self.systemComponentAccessEvent.lock()
        assert self.systemComponentAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentAccessEvent.set_target_from_component(source) == True
        assert self.systemComponentAccessEvent.targetId == 55
        assert self.systemComponentAccessEvent.targetClassUuid == source.uuid
        assert self.systemComponentAccessEvent.targetClassName == source.className
        assert self.systemComponentAccessEvent.targetClassId == 12
        assert self.systemComponentAccessEvent.targetClassCode == 0x120
        assert self.systemComponentAccessEvent.targetComponentName == source.componentName
        assert self.systemComponentAccessEvent.targetComponentType == source.componentType
        assert self.systemComponentAccessEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessEvent.set_target_from_component(badSource) == False
        assert self.systemComponentAccessEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessEvent.set_target_from_component(source) == False

        self.systemComponentAccessEvent.lock()
        assert self.systemComponentAccessEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAccessEvent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.systemComponentAccessEvent.accessorName == "new user"
        assert self.systemComponentAccessEvent.accessType == "write"
        assert self.systemComponentAccessEvent.targetComponentName == "new component"
        assert self.systemComponentAccessEvent.targetComponentType == "soundCard"
        assert self.systemComponentAccessEvent.targetSystemId == 8
        assert self.systemComponentAccessEvent.targetId == 43
        assert self.systemComponentAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAccessEvent.targetClassName == "NewTarget"
        assert self.systemComponentAccessEvent.targetClassId == 11
        assert self.systemComponentAccessEvent.targetClassCode == 257
        assert self.systemComponentAccessEvent.description == "updated"

        assert self.systemComponentAccessEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentAccessEvent.update("not_a_dict") == False
        assert self.systemComponentAccessEvent.update({"readOnly": True}) == True
        assert self.systemComponentAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAccessEvent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentAccessEvent.checksum
        assert "checksum" not in self.systemComponentAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAccessEvent(readOnly=False)
        assert target.from_dict(self.systemComponentAccessEvent.to_dict()) == True
        assert target == self.systemComponentAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAccessEvent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.systemComponentAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAccessEvent.uuid == "restored-uuid"
        assert self.systemComponentAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAccessEvent.checksum
        assert self.systemComponentAccessEvent.restore_identity({}) == False
        assert self.systemComponentAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAccessEvent.clone()
            assert clone.uuid != self.systemComponentAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAccessEvent = self.build_systemComponentAccessEvent(readOnly=True)
        assert lockedSystemComponentAccessEvent.unlock() == True
        assert lockedSystemComponentAccessEvent.instanceVersion == 2
        assert lockedSystemComponentAccessEvent.unlock() == False
        assert lockedSystemComponentAccessEvent.instanceVersion == 2
