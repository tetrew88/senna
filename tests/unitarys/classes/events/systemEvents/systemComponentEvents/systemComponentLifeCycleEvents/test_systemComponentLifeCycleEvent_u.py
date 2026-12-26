"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentLifeCycleEvent import *

class Test_systemComponentLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentLifeCycleEvent

            attribute:
                systemComponentLifeCycleEvent: class to test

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

    def build_systemComponentLifeCycleEvent(self, readOnly: bool = False):
        return SystemComponentLifeCycleEvent(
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
            eventType="systemComponentLifeCycleEvent",
            event="system component life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLifeCycleEvent",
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
            self.systemComponentLifeCycleEvent = self.build_systemComponentLifeCycleEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentLifeCycleEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentLifeCycleEvent, ClassEvent)
        assert isinstance(self.systemComponentLifeCycleEvent, Event)
        assert isinstance(self.systemComponentLifeCycleEvent, MainClass)
        assert isinstance(self.systemComponentLifeCycleEvent, Exception)

        assert self.systemComponentLifeCycleEvent.id == 1
        assert self.systemComponentLifeCycleEvent.targetComponentName == "test component"
        assert self.systemComponentLifeCycleEvent.targetComponentType == "graphicCard"
        assert self.systemComponentLifeCycleEvent.targetSystemId == 7
        assert self.systemComponentLifeCycleEvent.targetId == 42
        assert self.systemComponentLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentLifeCycleEvent.targetClassName == "TestTarget"
        assert self.systemComponentLifeCycleEvent.targetClassId == 10
        assert self.systemComponentLifeCycleEvent.targetClassCode == 256
        assert self.systemComponentLifeCycleEvent.eventType == "systemComponentLifeCycleEvent"
        assert self.systemComponentLifeCycleEvent.event == "system component life cycle event"
        assert self.systemComponentLifeCycleEvent.classType == "SystemComponentLifeCycleEvent"
        assert self.systemComponentLifeCycleEvent.className == "SystemComponentLifeCycleEvent"
        assert self.systemComponentLifeCycleEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentLifeCycleEvent = SystemComponentLifeCycleEvent()
        assert defaultSystemComponentLifeCycleEvent.id == 0
        assert defaultSystemComponentLifeCycleEvent.readOnly == True
        assert defaultSystemComponentLifeCycleEvent.targetComponentName == ""
        assert defaultSystemComponentLifeCycleEvent.targetComponentType == ""
        assert defaultSystemComponentLifeCycleEvent.targetSystemId == 0
        assert defaultSystemComponentLifeCycleEvent.targetId == 0
        assert defaultSystemComponentLifeCycleEvent.targetClassUuid == ""
        assert defaultSystemComponentLifeCycleEvent.targetClassName == ""
        assert defaultSystemComponentLifeCycleEvent.targetClassId == 0
        assert defaultSystemComponentLifeCycleEvent.targetClassCode == 0
        assert defaultSystemComponentLifeCycleEvent.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentLifeCycleEvent.event == "system component life cycle event"
        assert defaultSystemComponentLifeCycleEvent.eventCode == 0
        assert defaultSystemComponentLifeCycleEvent.eventLevel == 0
        assert defaultSystemComponentLifeCycleEvent.classType == "SystemComponentLifeCycleEvent"
        assert defaultSystemComponentLifeCycleEvent.className == "SystemComponentLifeCycleEvent"
        assert defaultSystemComponentLifeCycleEvent.isConform == True

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentLifeCycleEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentLifeCycleEvent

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
                SystemComponentLifeCycleEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentLifeCycleEvent.to_dict()
        createdSystemComponentLifeCycleEvent = SystemComponentLifeCycleEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert createdSystemComponentLifeCycleEvent == self.systemComponentLifeCycleEvent
        assert createdSystemComponentLifeCycleEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentLifeCycleEvent = SystemComponentLifeCycleEvent.__init_from_json__(self.systemComponentLifeCycleEvent.to_json())
        assert isinstance(createdSystemComponentLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert createdSystemComponentLifeCycleEvent == self.systemComponentLifeCycleEvent

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentLifeCycleEvent = SystemComponentLifeCycleEvent.__init_from_bytes__(self.systemComponentLifeCycleEvent.to_bytes())
        assert isinstance(createdSystemComponentLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert createdSystemComponentLifeCycleEvent == self.systemComponentLifeCycleEvent

        with self.assertRaises(TypeError):
            SystemComponentLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentLifeCycleEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentLifeCycleEvent, attributeName, newValue)
            assert getattr(self.systemComponentLifeCycleEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentLifeCycleEvent, attributeName, badValue)
            assert getattr(self.systemComponentLifeCycleEvent, attributeName) == newValue

            self.systemComponentLifeCycleEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentLifeCycleEvent, attributeName, newValue)
            self.systemComponentLifeCycleEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentLifeCycleEvent.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentLifeCycleEvent, attributeName)
            setattr(self.systemComponentLifeCycleEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentLifeCycleEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentLifeCycleEvent.check_attributes_conformity() == False
            assert self.systemComponentLifeCycleEvent.isConform == False
            assert str(self.systemComponentLifeCycleEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentLifeCycleEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentLifeCycleEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentLifeCycleEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentLifeCycleEvent.set_target_from_instance(source) == True
        assert self.systemComponentLifeCycleEvent.targetId == 55
        assert self.systemComponentLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemComponentLifeCycleEvent.targetClassName == source.className
        assert self.systemComponentLifeCycleEvent.targetClassId == 12
        assert self.systemComponentLifeCycleEvent.targetClassCode == 0x120
        assert self.systemComponentLifeCycleEvent.targetComponentName == source.componentName
        assert self.systemComponentLifeCycleEvent.targetComponentType == source.componentType
        assert self.systemComponentLifeCycleEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLifeCycleEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentLifeCycleEvent.set_target_from_instance(source) == False

        self.systemComponentLifeCycleEvent.lock()
        assert self.systemComponentLifeCycleEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentLifeCycleEvent.set_target_from_component(source) == True
        assert self.systemComponentLifeCycleEvent.targetId == 55
        assert self.systemComponentLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemComponentLifeCycleEvent.targetClassName == source.className
        assert self.systemComponentLifeCycleEvent.targetClassId == 12
        assert self.systemComponentLifeCycleEvent.targetClassCode == 0x120
        assert self.systemComponentLifeCycleEvent.targetComponentName == source.componentName
        assert self.systemComponentLifeCycleEvent.targetComponentType == source.componentType
        assert self.systemComponentLifeCycleEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLifeCycleEvent.set_target_from_component(badSource) == False
        assert self.systemComponentLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentLifeCycleEvent.set_target_from_component(source) == False

        self.systemComponentLifeCycleEvent.lock()
        assert self.systemComponentLifeCycleEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentLifeCycleEvent.update({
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
        assert self.systemComponentLifeCycleEvent.targetComponentName == "new component"
        assert self.systemComponentLifeCycleEvent.targetComponentType == "soundCard"
        assert self.systemComponentLifeCycleEvent.targetSystemId == 8
        assert self.systemComponentLifeCycleEvent.targetId == 43
        assert self.systemComponentLifeCycleEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentLifeCycleEvent.targetClassName == "NewTarget"
        assert self.systemComponentLifeCycleEvent.targetClassId == 11
        assert self.systemComponentLifeCycleEvent.targetClassCode == 257
        assert self.systemComponentLifeCycleEvent.description == "updated"

        assert self.systemComponentLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentLifeCycleEvent.update("not_a_dict") == False
        assert self.systemComponentLifeCycleEvent.update({"readOnly": True}) == True
        assert self.systemComponentLifeCycleEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentLifeCycleEvent.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentLifeCycleEvent.checksum
        assert "checksum" not in self.systemComponentLifeCycleEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentLifeCycleEvent(readOnly=False)
        assert target.from_dict(self.systemComponentLifeCycleEvent.to_dict()) == True
        assert target == self.systemComponentLifeCycleEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentLifeCycleEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentLifeCycleEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentLifeCycleEvent)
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
        assert self.systemComponentLifeCycleEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentLifeCycleEvent.uuid == "restored-uuid"
        assert self.systemComponentLifeCycleEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentLifeCycleEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentLifeCycleEvent.checksum
        assert self.systemComponentLifeCycleEvent.restore_identity({}) == False
        assert self.systemComponentLifeCycleEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentLifeCycleEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentLifeCycleEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentLifeCycleEvent.clone()
            assert clone.uuid != self.systemComponentLifeCycleEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentLifeCycleEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentLifeCycleEvent = self.build_systemComponentLifeCycleEvent(readOnly=True)
        assert lockedSystemComponentLifeCycleEvent.unlock() == True
        assert lockedSystemComponentLifeCycleEvent.instanceVersion == 2
        assert lockedSystemComponentLifeCycleEvent.unlock() == False
        assert lockedSystemComponentLifeCycleEvent.instanceVersion == 2
