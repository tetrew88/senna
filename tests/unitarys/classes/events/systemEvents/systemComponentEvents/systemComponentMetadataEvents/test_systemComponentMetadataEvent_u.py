"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentMetadataEvent import *

class Test_systemComponentMetadataEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentMetadataEvent

            attribute:
                systemComponentMetadataEvent: class to test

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

    def build_systemComponentMetadataEvent(self, readOnly: bool = False):
        return SystemComponentMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentMetadataEvent",
            event="system component metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentMetadataEvent",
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
            self.systemComponentMetadataEvent = self.build_systemComponentMetadataEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentMetadataEvent, SystemComponentMetadataEvent)
        assert isinstance(self.systemComponentMetadataEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.systemComponentMetadataEvent, ClassEvent)
        assert isinstance(self.systemComponentMetadataEvent, Event)
        assert isinstance(self.systemComponentMetadataEvent, MainClass)
        assert isinstance(self.systemComponentMetadataEvent, Exception)

        assert self.systemComponentMetadataEvent.id == 1
        assert self.systemComponentMetadataEvent.metadataField == "description"
        assert self.systemComponentMetadataEvent.modifiedKeys == ["description"]
        assert self.systemComponentMetadataEvent.targetComponentName == "test component"
        assert self.systemComponentMetadataEvent.targetComponentType == "graphicCard"
        assert self.systemComponentMetadataEvent.targetSystemId == 7
        assert self.systemComponentMetadataEvent.targetId == 42
        assert self.systemComponentMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentMetadataEvent.targetClassName == "TestTarget"
        assert self.systemComponentMetadataEvent.targetClassId == 10
        assert self.systemComponentMetadataEvent.targetClassCode == 256
        assert self.systemComponentMetadataEvent.eventType == "systemComponentMetadataEvent"
        assert self.systemComponentMetadataEvent.event == "system component metadata event"
        assert self.systemComponentMetadataEvent.classType == "SystemComponentMetadataEvent"
        assert self.systemComponentMetadataEvent.className == "SystemComponentMetadataEvent"
        assert self.systemComponentMetadataEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentMetadataEvent = SystemComponentMetadataEvent()
        assert defaultSystemComponentMetadataEvent.id == 0
        assert defaultSystemComponentMetadataEvent.readOnly == True
        assert defaultSystemComponentMetadataEvent.metadataField == ""
        assert defaultSystemComponentMetadataEvent.modifiedKeys == []
        assert defaultSystemComponentMetadataEvent.targetComponentName == ""
        assert defaultSystemComponentMetadataEvent.targetComponentType == ""
        assert defaultSystemComponentMetadataEvent.targetSystemId == 0
        assert defaultSystemComponentMetadataEvent.targetId == 0
        assert defaultSystemComponentMetadataEvent.targetClassUuid == ""
        assert defaultSystemComponentMetadataEvent.targetClassName == ""
        assert defaultSystemComponentMetadataEvent.targetClassId == 0
        assert defaultSystemComponentMetadataEvent.targetClassCode == 0
        assert defaultSystemComponentMetadataEvent.eventType == "systemComponentMetadataEvent"
        assert defaultSystemComponentMetadataEvent.event == "system component metadata event"
        assert defaultSystemComponentMetadataEvent.eventCode == 0
        assert defaultSystemComponentMetadataEvent.eventLevel == 0
        assert defaultSystemComponentMetadataEvent.classType == "SystemComponentMetadataEvent"
        assert defaultSystemComponentMetadataEvent.className == "SystemComponentMetadataEvent"
        assert defaultSystemComponentMetadataEvent.isConform == True

        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultSystemComponentMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentMetadataEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                SystemComponentMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentMetadataEvent.to_dict()
        createdSystemComponentMetadataEvent = SystemComponentMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentMetadataEvent, SystemComponentMetadataEvent)
        assert createdSystemComponentMetadataEvent == self.systemComponentMetadataEvent
        assert createdSystemComponentMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentMetadataEvent = SystemComponentMetadataEvent.__init_from_json__(self.systemComponentMetadataEvent.to_json())
        assert isinstance(createdSystemComponentMetadataEvent, SystemComponentMetadataEvent)
        assert createdSystemComponentMetadataEvent == self.systemComponentMetadataEvent

        with self.assertRaises(TypeError):
            SystemComponentMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentMetadataEvent = SystemComponentMetadataEvent.__init_from_bytes__(self.systemComponentMetadataEvent.to_bytes())
        assert isinstance(createdSystemComponentMetadataEvent, SystemComponentMetadataEvent)
        assert createdSystemComponentMetadataEvent == self.systemComponentMetadataEvent

        with self.assertRaises(TypeError):
            SystemComponentMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentMetadataEvent, attributeName, newValue)
            assert getattr(self.systemComponentMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentMetadataEvent, attributeName, badValue)
            assert getattr(self.systemComponentMetadataEvent, attributeName) == newValue

            self.systemComponentMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentMetadataEvent, attributeName, newValue)
            self.systemComponentMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentMetadataEvent, attributeName)
            setattr(self.systemComponentMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentMetadataEvent.check_attributes_conformity() == False
            assert self.systemComponentMetadataEvent.isConform == False
            assert str(self.systemComponentMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentMetadataEvent.set_target_from_instance(source) == True
        assert self.systemComponentMetadataEvent.targetId == 55
        assert self.systemComponentMetadataEvent.targetClassUuid == source.uuid
        assert self.systemComponentMetadataEvent.targetClassName == source.className
        assert self.systemComponentMetadataEvent.targetClassId == 12
        assert self.systemComponentMetadataEvent.targetClassCode == 0x120
        assert self.systemComponentMetadataEvent.targetComponentName == source.componentName
        assert self.systemComponentMetadataEvent.targetComponentType == source.componentType
        assert self.systemComponentMetadataEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentMetadataEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentMetadataEvent.set_target_from_instance(source) == False

        self.systemComponentMetadataEvent.lock()
        assert self.systemComponentMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentMetadataEvent.set_target_from_component(source) == True
        assert self.systemComponentMetadataEvent.targetId == 55
        assert self.systemComponentMetadataEvent.targetClassUuid == source.uuid
        assert self.systemComponentMetadataEvent.targetClassName == source.className
        assert self.systemComponentMetadataEvent.targetClassId == 12
        assert self.systemComponentMetadataEvent.targetClassCode == 0x120
        assert self.systemComponentMetadataEvent.targetComponentName == source.componentName
        assert self.systemComponentMetadataEvent.targetComponentType == source.componentType
        assert self.systemComponentMetadataEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentMetadataEvent.set_target_from_component(badSource) == False
        assert self.systemComponentMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentMetadataEvent.set_target_from_component(source) == False

        self.systemComponentMetadataEvent.lock()
        assert self.systemComponentMetadataEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.systemComponentMetadataEvent.metadataField == "tags"
        assert self.systemComponentMetadataEvent.modifiedKeys == ["tags"]
        assert self.systemComponentMetadataEvent.targetComponentName == "new component"
        assert self.systemComponentMetadataEvent.targetComponentType == "soundCard"
        assert self.systemComponentMetadataEvent.targetSystemId == 8
        assert self.systemComponentMetadataEvent.targetId == 43
        assert self.systemComponentMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentMetadataEvent.targetClassName == "NewTarget"
        assert self.systemComponentMetadataEvent.targetClassId == 11
        assert self.systemComponentMetadataEvent.targetClassCode == 257
        assert self.systemComponentMetadataEvent.description == "updated"

        assert self.systemComponentMetadataEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentMetadataEvent.update("not_a_dict") == False
        assert self.systemComponentMetadataEvent.update({"readOnly": True}) == True
        assert self.systemComponentMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentMetadataEvent.checksum
        assert "checksum" not in self.systemComponentMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentMetadataEvent(readOnly=False)
        assert target.from_dict(self.systemComponentMetadataEvent.to_dict()) == True
        assert target == self.systemComponentMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentMetadataEvent)
        assert "metadataField: description" in text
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
        assert self.systemComponentMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentMetadataEvent.uuid == "restored-uuid"
        assert self.systemComponentMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentMetadataEvent.checksum
        assert self.systemComponentMetadataEvent.restore_identity({}) == False
        assert self.systemComponentMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentMetadataEvent.clone()
            assert clone.uuid != self.systemComponentMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentMetadataEvent = self.build_systemComponentMetadataEvent(readOnly=True)
        assert lockedSystemComponentMetadataEvent.unlock() == True
        assert lockedSystemComponentMetadataEvent.instanceVersion == 2
        assert lockedSystemComponentMetadataEvent.unlock() == False
        assert lockedSystemComponentMetadataEvent.instanceVersion == 2
