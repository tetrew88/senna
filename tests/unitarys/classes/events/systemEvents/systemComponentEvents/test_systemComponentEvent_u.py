"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentEvent import *

class Test_systemComponentEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentEvent

            attribute:
                systemComponentEvent: class to test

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

    def build_systemComponentEvent(self, readOnly: bool = False):
        return SystemComponentEvent(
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
            eventType="systemComponentEvent",
            event="system component event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentEvent",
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
            self.systemComponentEvent = self.build_systemComponentEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentEvent, ClassEvent)
        assert isinstance(self.systemComponentEvent, Event)
        assert isinstance(self.systemComponentEvent, MainClass)
        assert isinstance(self.systemComponentEvent, Exception)

        assert self.systemComponentEvent.id == 1
        assert self.systemComponentEvent.targetComponentName == "test component"
        assert self.systemComponentEvent.targetComponentType == "graphicCard"
        assert self.systemComponentEvent.targetSystemId == 7
        assert self.systemComponentEvent.targetId == 42
        assert self.systemComponentEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentEvent.targetClassName == "TestTarget"
        assert self.systemComponentEvent.targetClassId == 10
        assert self.systemComponentEvent.targetClassCode == 256
        assert self.systemComponentEvent.eventType == "systemComponentEvent"
        assert self.systemComponentEvent.event == "system component event"
        assert self.systemComponentEvent.classType == "SystemComponentEvent"
        assert self.systemComponentEvent.className == "SystemComponentEvent"
        assert self.systemComponentEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentEvent = SystemComponentEvent()
        assert defaultSystemComponentEvent.id == 0
        assert defaultSystemComponentEvent.readOnly == True
        assert defaultSystemComponentEvent.targetComponentName == ""
        assert defaultSystemComponentEvent.targetComponentType == ""
        assert defaultSystemComponentEvent.targetSystemId == 0
        assert defaultSystemComponentEvent.targetId == 0
        assert defaultSystemComponentEvent.targetClassUuid == ""
        assert defaultSystemComponentEvent.targetClassName == ""
        assert defaultSystemComponentEvent.targetClassId == 0
        assert defaultSystemComponentEvent.targetClassCode == 0
        assert defaultSystemComponentEvent.eventType == "systemComponentEvent"
        assert defaultSystemComponentEvent.event == "system component event"
        assert defaultSystemComponentEvent.eventCode == 0
        assert defaultSystemComponentEvent.eventLevel == 0
        assert defaultSystemComponentEvent.classType == "SystemComponentEvent"
        assert defaultSystemComponentEvent.className == "SystemComponentEvent"
        assert defaultSystemComponentEvent.isConform == True

        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentEvent

        for attributeName, badValue in [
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
                SystemComponentEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentEvent.to_dict()
        createdSystemComponentEvent = SystemComponentEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentEvent, SystemComponentEvent)
        assert createdSystemComponentEvent == self.systemComponentEvent
        assert createdSystemComponentEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentEvent = SystemComponentEvent.__init_from_json__(self.systemComponentEvent.to_json())
        assert isinstance(createdSystemComponentEvent, SystemComponentEvent)
        assert createdSystemComponentEvent == self.systemComponentEvent

        with self.assertRaises(TypeError):
            SystemComponentEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentEvent = SystemComponentEvent.__init_from_bytes__(self.systemComponentEvent.to_bytes())
        assert isinstance(createdSystemComponentEvent, SystemComponentEvent)
        assert createdSystemComponentEvent == self.systemComponentEvent

        with self.assertRaises(TypeError):
            SystemComponentEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentEvent, attributeName, newValue)
            assert getattr(self.systemComponentEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentEvent, attributeName, badValue)
            assert getattr(self.systemComponentEvent, attributeName) == newValue

            self.systemComponentEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentEvent, attributeName, newValue)
            self.systemComponentEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentEvent, attributeName)
            setattr(self.systemComponentEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentEvent.check_attributes_conformity() == False
            assert self.systemComponentEvent.isConform == False
            assert str(self.systemComponentEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentEvent.set_target_from_instance(source) == True
        assert self.systemComponentEvent.targetId == 55
        assert self.systemComponentEvent.targetClassUuid == source.uuid
        assert self.systemComponentEvent.targetClassName == source.className
        assert self.systemComponentEvent.targetClassId == 12
        assert self.systemComponentEvent.targetClassCode == 0x120
        assert self.systemComponentEvent.targetComponentName == source.componentName
        assert self.systemComponentEvent.targetComponentType == source.componentType
        assert self.systemComponentEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentEvent.set_target_from_instance(source) == False

        self.systemComponentEvent.lock()
        assert self.systemComponentEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentEvent.set_target_from_component(source) == True
        assert self.systemComponentEvent.targetId == 55
        assert self.systemComponentEvent.targetClassUuid == source.uuid
        assert self.systemComponentEvent.targetClassName == source.className
        assert self.systemComponentEvent.targetClassId == 12
        assert self.systemComponentEvent.targetClassCode == 0x120
        assert self.systemComponentEvent.targetComponentName == source.componentName
        assert self.systemComponentEvent.targetComponentType == source.componentType
        assert self.systemComponentEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentEvent.set_target_from_component(badSource) == False
        assert self.systemComponentEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentEvent.set_target_from_component(source) == False

        self.systemComponentEvent.lock()
        assert self.systemComponentEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentEvent.update({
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
        assert self.systemComponentEvent.targetComponentName == "new component"
        assert self.systemComponentEvent.targetComponentType == "soundCard"
        assert self.systemComponentEvent.targetSystemId == 8
        assert self.systemComponentEvent.targetId == 43
        assert self.systemComponentEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentEvent.targetClassName == "NewTarget"
        assert self.systemComponentEvent.targetClassId == 11
        assert self.systemComponentEvent.targetClassCode == 257
        assert self.systemComponentEvent.description == "updated"

        assert self.systemComponentEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentEvent.update("not_a_dict") == False
        assert self.systemComponentEvent.update({"readOnly": True}) == True
        assert self.systemComponentEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentEvent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentEvent.checksum
        assert "checksum" not in self.systemComponentEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentEvent(readOnly=False)
        assert target.from_dict(self.systemComponentEvent.to_dict()) == True
        assert target == self.systemComponentEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentEvent)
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
        assert self.systemComponentEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentEvent.uuid == "restored-uuid"
        assert self.systemComponentEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentEvent.checksum
        assert self.systemComponentEvent.restore_identity({}) == False
        assert self.systemComponentEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentEvent.clone()
            assert clone.uuid != self.systemComponentEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentEvent = self.build_systemComponentEvent(readOnly=True)
        assert lockedSystemComponentEvent.unlock() == True
        assert lockedSystemComponentEvent.instanceVersion == 2
        assert lockedSystemComponentEvent.unlock() == False
        assert lockedSystemComponentEvent.instanceVersion == 2
