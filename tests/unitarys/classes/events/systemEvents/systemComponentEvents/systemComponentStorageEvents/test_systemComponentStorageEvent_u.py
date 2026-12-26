"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentStorageEvent import *

class Test_systemComponentStorageEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentStorageEvent

            attribute:
                systemComponentStorageEvent: class to test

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

    def build_systemComponentStorageEvent(self, readOnly: bool = False):
        return SystemComponentStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentStorageEvent",
            event="system component storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentStorageEvent",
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
            self.systemComponentStorageEvent = self.build_systemComponentStorageEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentStorageEvent, SystemComponentStorageEvent)
        assert isinstance(self.systemComponentStorageEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentStorageEvent, ClassStorageEvent)
        assert isinstance(self.systemComponentStorageEvent, ClassEvent)
        assert isinstance(self.systemComponentStorageEvent, Event)
        assert isinstance(self.systemComponentStorageEvent, MainClass)
        assert isinstance(self.systemComponentStorageEvent, Exception)

        assert self.systemComponentStorageEvent.id == 1
        assert self.systemComponentStorageEvent.storageName == "test storage"
        assert self.systemComponentStorageEvent.storageAction == "saved"
        assert self.systemComponentStorageEvent.targetComponentName == "test component"
        assert self.systemComponentStorageEvent.targetComponentType == "graphicCard"
        assert self.systemComponentStorageEvent.targetSystemId == 7
        assert self.systemComponentStorageEvent.targetId == 42
        assert self.systemComponentStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentStorageEvent.targetClassName == "TestTarget"
        assert self.systemComponentStorageEvent.targetClassId == 10
        assert self.systemComponentStorageEvent.targetClassCode == 256
        assert self.systemComponentStorageEvent.eventType == "systemComponentStorageEvent"
        assert self.systemComponentStorageEvent.event == "system component storage event"
        assert self.systemComponentStorageEvent.classType == "SystemComponentStorageEvent"
        assert self.systemComponentStorageEvent.className == "SystemComponentStorageEvent"
        assert self.systemComponentStorageEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentStorageEvent = SystemComponentStorageEvent()
        assert defaultSystemComponentStorageEvent.id == 0
        assert defaultSystemComponentStorageEvent.readOnly == True
        assert defaultSystemComponentStorageEvent.storageName == ""
        assert defaultSystemComponentStorageEvent.storageAction == ""
        assert defaultSystemComponentStorageEvent.targetComponentName == ""
        assert defaultSystemComponentStorageEvent.targetComponentType == ""
        assert defaultSystemComponentStorageEvent.targetSystemId == 0
        assert defaultSystemComponentStorageEvent.targetId == 0
        assert defaultSystemComponentStorageEvent.targetClassUuid == ""
        assert defaultSystemComponentStorageEvent.targetClassName == ""
        assert defaultSystemComponentStorageEvent.targetClassId == 0
        assert defaultSystemComponentStorageEvent.targetClassCode == 0
        assert defaultSystemComponentStorageEvent.eventType == "systemComponentStorageEvent"
        assert defaultSystemComponentStorageEvent.event == "system component storage event"
        assert defaultSystemComponentStorageEvent.eventCode == 0
        assert defaultSystemComponentStorageEvent.eventLevel == 0
        assert defaultSystemComponentStorageEvent.classType == "SystemComponentStorageEvent"
        assert defaultSystemComponentStorageEvent.className == "SystemComponentStorageEvent"
        assert defaultSystemComponentStorageEvent.isConform == True

        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemComponentStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentStorageEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentStorageEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentStorageEvent

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                SystemComponentStorageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentStorageEvent.to_dict()
        createdSystemComponentStorageEvent = SystemComponentStorageEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentStorageEvent, SystemComponentStorageEvent)
        assert createdSystemComponentStorageEvent == self.systemComponentStorageEvent
        assert createdSystemComponentStorageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentStorageEvent = SystemComponentStorageEvent.__init_from_json__(self.systemComponentStorageEvent.to_json())
        assert isinstance(createdSystemComponentStorageEvent, SystemComponentStorageEvent)
        assert createdSystemComponentStorageEvent == self.systemComponentStorageEvent

        with self.assertRaises(TypeError):
            SystemComponentStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentStorageEvent = SystemComponentStorageEvent.__init_from_bytes__(self.systemComponentStorageEvent.to_bytes())
        assert isinstance(createdSystemComponentStorageEvent, SystemComponentStorageEvent)
        assert createdSystemComponentStorageEvent == self.systemComponentStorageEvent

        with self.assertRaises(TypeError):
            SystemComponentStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentStorageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentStorageEvent, attributeName, newValue)
            assert getattr(self.systemComponentStorageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentStorageEvent, attributeName, badValue)
            assert getattr(self.systemComponentStorageEvent, attributeName) == newValue

            self.systemComponentStorageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentStorageEvent, attributeName, newValue)
            self.systemComponentStorageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentStorageEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentStorageEvent, attributeName)
            setattr(self.systemComponentStorageEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentStorageEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentStorageEvent.check_attributes_conformity() == False
            assert self.systemComponentStorageEvent.isConform == False
            assert str(self.systemComponentStorageEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentStorageEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentStorageEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentStorageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentStorageEvent.set_target_from_instance(source) == True
        assert self.systemComponentStorageEvent.targetId == 55
        assert self.systemComponentStorageEvent.targetClassUuid == source.uuid
        assert self.systemComponentStorageEvent.targetClassName == source.className
        assert self.systemComponentStorageEvent.targetClassId == 12
        assert self.systemComponentStorageEvent.targetClassCode == 0x120
        assert self.systemComponentStorageEvent.targetComponentName == source.componentName
        assert self.systemComponentStorageEvent.targetComponentType == source.componentType
        assert self.systemComponentStorageEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStorageEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentStorageEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentStorageEvent.set_target_from_instance(source) == False

        self.systemComponentStorageEvent.lock()
        assert self.systemComponentStorageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentStorageEvent.set_target_from_component(source) == True
        assert self.systemComponentStorageEvent.targetId == 55
        assert self.systemComponentStorageEvent.targetClassUuid == source.uuid
        assert self.systemComponentStorageEvent.targetClassName == source.className
        assert self.systemComponentStorageEvent.targetClassId == 12
        assert self.systemComponentStorageEvent.targetClassCode == 0x120
        assert self.systemComponentStorageEvent.targetComponentName == source.componentName
        assert self.systemComponentStorageEvent.targetComponentType == source.componentType
        assert self.systemComponentStorageEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentStorageEvent.set_target_from_component(badSource) == False
        assert self.systemComponentStorageEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentStorageEvent.set_target_from_component(source) == False

        self.systemComponentStorageEvent.lock()
        assert self.systemComponentStorageEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentStorageEvent.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.systemComponentStorageEvent.storageName == "new storage"
        assert self.systemComponentStorageEvent.storageAction == "loaded"
        assert self.systemComponentStorageEvent.targetComponentName == "new component"
        assert self.systemComponentStorageEvent.targetComponentType == "soundCard"
        assert self.systemComponentStorageEvent.targetSystemId == 8
        assert self.systemComponentStorageEvent.targetId == 43
        assert self.systemComponentStorageEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentStorageEvent.targetClassName == "NewTarget"
        assert self.systemComponentStorageEvent.targetClassId == 11
        assert self.systemComponentStorageEvent.targetClassCode == 257
        assert self.systemComponentStorageEvent.description == "updated"

        assert self.systemComponentStorageEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentStorageEvent.update("not_a_dict") == False
        assert self.systemComponentStorageEvent.update({"readOnly": True}) == True
        assert self.systemComponentStorageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentStorageEvent.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentStorageEvent.checksum
        assert "checksum" not in self.systemComponentStorageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentStorageEvent(readOnly=False)
        assert target.from_dict(self.systemComponentStorageEvent.to_dict()) == True
        assert target == self.systemComponentStorageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentStorageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentStorageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentStorageEvent)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.systemComponentStorageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentStorageEvent.uuid == "restored-uuid"
        assert self.systemComponentStorageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentStorageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentStorageEvent.checksum
        assert self.systemComponentStorageEvent.restore_identity({}) == False
        assert self.systemComponentStorageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentStorageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentStorageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentStorageEvent.clone()
            assert clone.uuid != self.systemComponentStorageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentStorageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentStorageEvent = self.build_systemComponentStorageEvent(readOnly=True)
        assert lockedSystemComponentStorageEvent.unlock() == True
        assert lockedSystemComponentStorageEvent.instanceVersion == 2
        assert lockedSystemComponentStorageEvent.unlock() == False
        assert lockedSystemComponentStorageEvent.instanceVersion == 2
