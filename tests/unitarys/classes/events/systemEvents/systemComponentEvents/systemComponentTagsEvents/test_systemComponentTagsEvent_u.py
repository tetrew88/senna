"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsEvent import *

class Test_systemComponentTagsEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentTagsEvent

            attribute:
                systemComponentTagsEvent: class to test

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

    def build_systemComponentTagsEvent(self, readOnly: bool = False):
        return SystemComponentTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagsEvent",
            event="system component tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsEvent",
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
            self.systemComponentTagsEvent = self.build_systemComponentTagsEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTagsEvent, SystemComponentTagsEvent)
        assert isinstance(self.systemComponentTagsEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentTagsEvent, ClassTagsEvent)
        assert isinstance(self.systemComponentTagsEvent, ClassEvent)
        assert isinstance(self.systemComponentTagsEvent, Event)
        assert isinstance(self.systemComponentTagsEvent, MainClass)
        assert isinstance(self.systemComponentTagsEvent, Exception)

        assert self.systemComponentTagsEvent.id == 1
        assert self.systemComponentTagsEvent.tagAction == "added"
        assert self.systemComponentTagsEvent.targetTag == "office"
        assert self.systemComponentTagsEvent.targetComponentName == "test component"
        assert self.systemComponentTagsEvent.targetComponentType == "graphicCard"
        assert self.systemComponentTagsEvent.targetSystemId == 7
        assert self.systemComponentTagsEvent.targetId == 42
        assert self.systemComponentTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTagsEvent.targetClassName == "TestTarget"
        assert self.systemComponentTagsEvent.targetClassId == 10
        assert self.systemComponentTagsEvent.targetClassCode == 256
        assert self.systemComponentTagsEvent.eventType == "systemComponentTagsEvent"
        assert self.systemComponentTagsEvent.event == "system component tags event"
        assert self.systemComponentTagsEvent.classType == "SystemComponentTagsEvent"
        assert self.systemComponentTagsEvent.className == "SystemComponentTagsEvent"
        assert self.systemComponentTagsEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentTagsEvent = SystemComponentTagsEvent()
        assert defaultSystemComponentTagsEvent.id == 0
        assert defaultSystemComponentTagsEvent.readOnly == True
        assert defaultSystemComponentTagsEvent.tagAction == ""
        assert defaultSystemComponentTagsEvent.targetTag == ""
        assert defaultSystemComponentTagsEvent.targetComponentName == ""
        assert defaultSystemComponentTagsEvent.targetComponentType == ""
        assert defaultSystemComponentTagsEvent.targetSystemId == 0
        assert defaultSystemComponentTagsEvent.targetId == 0
        assert defaultSystemComponentTagsEvent.targetClassUuid == ""
        assert defaultSystemComponentTagsEvent.targetClassName == ""
        assert defaultSystemComponentTagsEvent.targetClassId == 0
        assert defaultSystemComponentTagsEvent.targetClassCode == 0
        assert defaultSystemComponentTagsEvent.eventType == "systemComponentTagsEvent"
        assert defaultSystemComponentTagsEvent.event == "system component tags event"
        assert defaultSystemComponentTagsEvent.eventCode == 0
        assert defaultSystemComponentTagsEvent.eventLevel == 0
        assert defaultSystemComponentTagsEvent.classType == "SystemComponentTagsEvent"
        assert defaultSystemComponentTagsEvent.className == "SystemComponentTagsEvent"
        assert defaultSystemComponentTagsEvent.isConform == True

        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultSystemComponentTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemComponentTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTagsEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemComponentTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTagsEvent.to_dict()
        createdSystemComponentTagsEvent = SystemComponentTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTagsEvent, SystemComponentTagsEvent)
        assert createdSystemComponentTagsEvent == self.systemComponentTagsEvent
        assert createdSystemComponentTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTagsEvent = SystemComponentTagsEvent.__init_from_json__(self.systemComponentTagsEvent.to_json())
        assert isinstance(createdSystemComponentTagsEvent, SystemComponentTagsEvent)
        assert createdSystemComponentTagsEvent == self.systemComponentTagsEvent

        with self.assertRaises(TypeError):
            SystemComponentTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTagsEvent = SystemComponentTagsEvent.__init_from_bytes__(self.systemComponentTagsEvent.to_bytes())
        assert isinstance(createdSystemComponentTagsEvent, SystemComponentTagsEvent)
        assert createdSystemComponentTagsEvent == self.systemComponentTagsEvent

        with self.assertRaises(TypeError):
            SystemComponentTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentTagsEvent, attributeName, newValue)
            assert getattr(self.systemComponentTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTagsEvent, attributeName, badValue)
            assert getattr(self.systemComponentTagsEvent, attributeName) == newValue

            self.systemComponentTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTagsEvent, attributeName, newValue)
            self.systemComponentTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentTagsEvent, attributeName)
            setattr(self.systemComponentTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTagsEvent.check_attributes_conformity() == False
            assert self.systemComponentTagsEvent.isConform == False
            assert str(self.systemComponentTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTagsEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTagsEvent.set_target_from_instance(source) == True
        assert self.systemComponentTagsEvent.targetId == 55
        assert self.systemComponentTagsEvent.targetClassUuid == source.uuid
        assert self.systemComponentTagsEvent.targetClassName == source.className
        assert self.systemComponentTagsEvent.targetClassId == 12
        assert self.systemComponentTagsEvent.targetClassCode == 0x120
        assert self.systemComponentTagsEvent.targetComponentName == source.componentName
        assert self.systemComponentTagsEvent.targetComponentType == source.componentType
        assert self.systemComponentTagsEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentTagsEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsEvent.set_target_from_instance(source) == False

        self.systemComponentTagsEvent.lock()
        assert self.systemComponentTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTagsEvent.set_target_from_component(source) == True
        assert self.systemComponentTagsEvent.targetId == 55
        assert self.systemComponentTagsEvent.targetClassUuid == source.uuid
        assert self.systemComponentTagsEvent.targetClassName == source.className
        assert self.systemComponentTagsEvent.targetClassId == 12
        assert self.systemComponentTagsEvent.targetClassCode == 0x120
        assert self.systemComponentTagsEvent.targetComponentName == source.componentName
        assert self.systemComponentTagsEvent.targetComponentType == source.componentType
        assert self.systemComponentTagsEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsEvent.set_target_from_component(badSource) == False
        assert self.systemComponentTagsEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsEvent.set_target_from_component(source) == False

        self.systemComponentTagsEvent.lock()
        assert self.systemComponentTagsEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemComponentTagsEvent.tagAction == "removed"
        assert self.systemComponentTagsEvent.targetTag == "home"
        assert self.systemComponentTagsEvent.targetComponentName == "new component"
        assert self.systemComponentTagsEvent.targetComponentType == "soundCard"
        assert self.systemComponentTagsEvent.targetSystemId == 8
        assert self.systemComponentTagsEvent.targetId == 43
        assert self.systemComponentTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTagsEvent.targetClassName == "NewTarget"
        assert self.systemComponentTagsEvent.targetClassId == 11
        assert self.systemComponentTagsEvent.targetClassCode == 257
        assert self.systemComponentTagsEvent.description == "updated"

        assert self.systemComponentTagsEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentTagsEvent.update("not_a_dict") == False
        assert self.systemComponentTagsEvent.update({"readOnly": True}) == True
        assert self.systemComponentTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentTagsEvent.checksum
        assert "checksum" not in self.systemComponentTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTagsEvent(readOnly=False)
        assert target.from_dict(self.systemComponentTagsEvent.to_dict()) == True
        assert target == self.systemComponentTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemComponentTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTagsEvent.uuid == "restored-uuid"
        assert self.systemComponentTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTagsEvent.checksum
        assert self.systemComponentTagsEvent.restore_identity({}) == False
        assert self.systemComponentTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTagsEvent.clone()
            assert clone.uuid != self.systemComponentTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTagsEvent = self.build_systemComponentTagsEvent(readOnly=True)
        assert lockedSystemComponentTagsEvent.unlock() == True
        assert lockedSystemComponentTagsEvent.instanceVersion == 2
        assert lockedSystemComponentTagsEvent.unlock() == False
        assert lockedSystemComponentTagsEvent.instanceVersion == 2
