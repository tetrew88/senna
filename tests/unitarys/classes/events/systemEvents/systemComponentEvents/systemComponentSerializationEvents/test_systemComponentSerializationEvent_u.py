"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerializationEvent import *

class Test_systemComponentSerializationEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentSerializationEvent

            attribute:
                systemComponentSerializationEvent: class to test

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

    def build_systemComponentSerializationEvent(self, readOnly: bool = False):
        return SystemComponentSerializationEvent(
            id=1,
            serializationFormat="json",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentSerializationEvent",
            event="system component serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerializationEvent",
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
            self.systemComponentSerializationEvent = self.build_systemComponentSerializationEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentSerializationEvent, SystemComponentSerializationEvent)
        assert isinstance(self.systemComponentSerializationEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.systemComponentSerializationEvent, ClassEvent)
        assert isinstance(self.systemComponentSerializationEvent, Event)
        assert isinstance(self.systemComponentSerializationEvent, MainClass)
        assert isinstance(self.systemComponentSerializationEvent, Exception)

        assert self.systemComponentSerializationEvent.id == 1
        assert self.systemComponentSerializationEvent.serializationFormat == "json"
        assert self.systemComponentSerializationEvent.targetComponentName == "test component"
        assert self.systemComponentSerializationEvent.targetComponentType == "graphicCard"
        assert self.systemComponentSerializationEvent.targetSystemId == 7
        assert self.systemComponentSerializationEvent.targetId == 42
        assert self.systemComponentSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentSerializationEvent.targetClassName == "TestTarget"
        assert self.systemComponentSerializationEvent.targetClassId == 10
        assert self.systemComponentSerializationEvent.targetClassCode == 256
        assert self.systemComponentSerializationEvent.eventType == "systemComponentSerializationEvent"
        assert self.systemComponentSerializationEvent.event == "system component serialization event"
        assert self.systemComponentSerializationEvent.classType == "SystemComponentSerializationEvent"
        assert self.systemComponentSerializationEvent.className == "SystemComponentSerializationEvent"
        assert self.systemComponentSerializationEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentSerializationEvent = SystemComponentSerializationEvent()
        assert defaultSystemComponentSerializationEvent.id == 0
        assert defaultSystemComponentSerializationEvent.readOnly == True
        assert defaultSystemComponentSerializationEvent.serializationFormat == "json"
        assert defaultSystemComponentSerializationEvent.targetComponentName == ""
        assert defaultSystemComponentSerializationEvent.targetComponentType == ""
        assert defaultSystemComponentSerializationEvent.targetSystemId == 0
        assert defaultSystemComponentSerializationEvent.targetId == 0
        assert defaultSystemComponentSerializationEvent.targetClassUuid == ""
        assert defaultSystemComponentSerializationEvent.targetClassName == ""
        assert defaultSystemComponentSerializationEvent.targetClassId == 0
        assert defaultSystemComponentSerializationEvent.targetClassCode == 0
        assert defaultSystemComponentSerializationEvent.eventType == "systemComponentSerializationEvent"
        assert defaultSystemComponentSerializationEvent.event == "system component serialization event"
        assert defaultSystemComponentSerializationEvent.eventCode == 0
        assert defaultSystemComponentSerializationEvent.eventLevel == 0
        assert defaultSystemComponentSerializationEvent.classType == "SystemComponentSerializationEvent"
        assert defaultSystemComponentSerializationEvent.className == "SystemComponentSerializationEvent"
        assert defaultSystemComponentSerializationEvent.isConform == True

        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemComponentSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemComponentSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentSerializationEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                SystemComponentSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentSerializationEvent.to_dict()
        createdSystemComponentSerializationEvent = SystemComponentSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentSerializationEvent, SystemComponentSerializationEvent)
        assert createdSystemComponentSerializationEvent == self.systemComponentSerializationEvent
        assert createdSystemComponentSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentSerializationEvent = SystemComponentSerializationEvent.__init_from_json__(self.systemComponentSerializationEvent.to_json())
        assert isinstance(createdSystemComponentSerializationEvent, SystemComponentSerializationEvent)
        assert createdSystemComponentSerializationEvent == self.systemComponentSerializationEvent

        with self.assertRaises(TypeError):
            SystemComponentSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentSerializationEvent = SystemComponentSerializationEvent.__init_from_bytes__(self.systemComponentSerializationEvent.to_bytes())
        assert isinstance(createdSystemComponentSerializationEvent, SystemComponentSerializationEvent)
        assert createdSystemComponentSerializationEvent == self.systemComponentSerializationEvent

        with self.assertRaises(TypeError):
            SystemComponentSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentSerializationEvent, attributeName, newValue)
            assert getattr(self.systemComponentSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentSerializationEvent, attributeName, badValue)
            assert getattr(self.systemComponentSerializationEvent, attributeName) == newValue

            self.systemComponentSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentSerializationEvent, attributeName, newValue)
            self.systemComponentSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentSerializationEvent, attributeName)
            setattr(self.systemComponentSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentSerializationEvent.check_attributes_conformity() == False
            assert self.systemComponentSerializationEvent.isConform == False
            assert str(self.systemComponentSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentSerializationEvent.set_target_from_instance(source) == True
        assert self.systemComponentSerializationEvent.targetId == 55
        assert self.systemComponentSerializationEvent.targetClassUuid == source.uuid
        assert self.systemComponentSerializationEvent.targetClassName == source.className
        assert self.systemComponentSerializationEvent.targetClassId == 12
        assert self.systemComponentSerializationEvent.targetClassCode == 0x120
        assert self.systemComponentSerializationEvent.targetComponentName == source.componentName
        assert self.systemComponentSerializationEvent.targetComponentType == source.componentType
        assert self.systemComponentSerializationEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerializationEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerializationEvent.set_target_from_instance(source) == False

        self.systemComponentSerializationEvent.lock()
        assert self.systemComponentSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentSerializationEvent.set_target_from_component(source) == True
        assert self.systemComponentSerializationEvent.targetId == 55
        assert self.systemComponentSerializationEvent.targetClassUuid == source.uuid
        assert self.systemComponentSerializationEvent.targetClassName == source.className
        assert self.systemComponentSerializationEvent.targetClassId == 12
        assert self.systemComponentSerializationEvent.targetClassCode == 0x120
        assert self.systemComponentSerializationEvent.targetComponentName == source.componentName
        assert self.systemComponentSerializationEvent.targetComponentType == source.componentType
        assert self.systemComponentSerializationEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerializationEvent.set_target_from_component(badSource) == False
        assert self.systemComponentSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerializationEvent.set_target_from_component(source) == False

        self.systemComponentSerializationEvent.lock()
        assert self.systemComponentSerializationEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentSerializationEvent.update({
            "serializationFormat": "bytes",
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
        assert self.systemComponentSerializationEvent.serializationFormat == "bytes"
        assert self.systemComponentSerializationEvent.targetComponentName == "new component"
        assert self.systemComponentSerializationEvent.targetComponentType == "soundCard"
        assert self.systemComponentSerializationEvent.targetSystemId == 8
        assert self.systemComponentSerializationEvent.targetId == 43
        assert self.systemComponentSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentSerializationEvent.targetClassName == "NewTarget"
        assert self.systemComponentSerializationEvent.targetClassId == 11
        assert self.systemComponentSerializationEvent.targetClassCode == 257
        assert self.systemComponentSerializationEvent.description == "updated"

        assert self.systemComponentSerializationEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentSerializationEvent.update("not_a_dict") == False
        assert self.systemComponentSerializationEvent.update({"readOnly": True}) == True
        assert self.systemComponentSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentSerializationEvent.checksum
        assert "checksum" not in self.systemComponentSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentSerializationEvent(readOnly=False)
        assert target.from_dict(self.systemComponentSerializationEvent.to_dict()) == True
        assert target == self.systemComponentSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentSerializationEvent)
        assert "serializationFormat: json" in text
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
        assert self.systemComponentSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentSerializationEvent.uuid == "restored-uuid"
        assert self.systemComponentSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentSerializationEvent.checksum
        assert self.systemComponentSerializationEvent.restore_identity({}) == False
        assert self.systemComponentSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentSerializationEvent.clone()
            assert clone.uuid != self.systemComponentSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentSerializationEvent = self.build_systemComponentSerializationEvent(readOnly=True)
        assert lockedSystemComponentSerializationEvent.unlock() == True
        assert lockedSystemComponentSerializationEvent.instanceVersion == 2
        assert lockedSystemComponentSerializationEvent.unlock() == False
        assert lockedSystemComponentSerializationEvent.instanceVersion == 2
