"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentUnregistered import *

class Test_systemComponentUnregistered_u(unittest.TestCase):
    """
        testing class of the SystemComponentUnregistered

            attribute:
                systemComponentUnregistered: class to test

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

    def build_systemComponentUnregistered(self, readOnly: bool = False):
        return SystemComponentUnregistered(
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
            eventType="systemComponentUnregistered",
            event="system component unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUnregistered",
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
            self.systemComponentUnregistered = self.build_systemComponentUnregistered()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentUnregistered, SystemComponentUnregistered)
        assert isinstance(self.systemComponentUnregistered, SystemComponentStorageEvent)
        assert isinstance(self.systemComponentUnregistered, SystemComponentEvent)
        assert isinstance(self.systemComponentUnregistered, ClassStorageEvent)
        assert isinstance(self.systemComponentUnregistered, ClassEvent)
        assert isinstance(self.systemComponentUnregistered, Event)
        assert isinstance(self.systemComponentUnregistered, MainClass)
        assert isinstance(self.systemComponentUnregistered, Exception)

        assert self.systemComponentUnregistered.id == 1
        assert self.systemComponentUnregistered.storageName == "test storage"
        assert self.systemComponentUnregistered.storageAction == "saved"
        assert self.systemComponentUnregistered.targetComponentName == "test component"
        assert self.systemComponentUnregistered.targetComponentType == "graphicCard"
        assert self.systemComponentUnregistered.targetSystemId == 7
        assert self.systemComponentUnregistered.targetId == 42
        assert self.systemComponentUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentUnregistered.targetClassName == "TestTarget"
        assert self.systemComponentUnregistered.targetClassId == 10
        assert self.systemComponentUnregistered.targetClassCode == 256
        assert self.systemComponentUnregistered.eventType == "systemComponentUnregistered"
        assert self.systemComponentUnregistered.event == "system component unregistered"
        assert self.systemComponentUnregistered.classType == "SystemComponentUnregistered"
        assert self.systemComponentUnregistered.className == "SystemComponentUnregistered"
        assert self.systemComponentUnregistered.isConform == True

    def test_creation(self):
        defaultSystemComponentUnregistered = SystemComponentUnregistered()
        assert defaultSystemComponentUnregistered.id == 0
        assert defaultSystemComponentUnregistered.readOnly == True
        assert defaultSystemComponentUnregistered.storageName == ""
        assert defaultSystemComponentUnregistered.storageAction == "unregister"
        assert defaultSystemComponentUnregistered.targetComponentName == ""
        assert defaultSystemComponentUnregistered.targetComponentType == ""
        assert defaultSystemComponentUnregistered.targetSystemId == 0
        assert defaultSystemComponentUnregistered.targetId == 0
        assert defaultSystemComponentUnregistered.targetClassUuid == ""
        assert defaultSystemComponentUnregistered.targetClassName == ""
        assert defaultSystemComponentUnregistered.targetClassId == 0
        assert defaultSystemComponentUnregistered.targetClassCode == 0
        assert defaultSystemComponentUnregistered.eventType == "systemComponentStorageEvent"
        assert defaultSystemComponentUnregistered.event == "system component unregistered"
        assert defaultSystemComponentUnregistered.eventCode == 0
        assert defaultSystemComponentUnregistered.eventLevel == 0
        assert defaultSystemComponentUnregistered.classType == "SystemComponentUnregistered"
        assert defaultSystemComponentUnregistered.className == "SystemComponentUnregistered"
        assert defaultSystemComponentUnregistered.isConform == True

        with self.assertRaises(SystemComponentUnregistered):
            raise defaultSystemComponentUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemComponentUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentUnregistered
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentUnregistered
        with self.assertRaises(Event):
            raise defaultSystemComponentUnregistered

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
                SystemComponentUnregistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentUnregistered.to_dict()
        createdSystemComponentUnregistered = SystemComponentUnregistered.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentUnregistered, SystemComponentUnregistered)
        assert createdSystemComponentUnregistered == self.systemComponentUnregistered
        assert createdSystemComponentUnregistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnregistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentUnregistered = SystemComponentUnregistered.__init_from_json__(self.systemComponentUnregistered.to_json())
        assert isinstance(createdSystemComponentUnregistered, SystemComponentUnregistered)
        assert createdSystemComponentUnregistered == self.systemComponentUnregistered

        with self.assertRaises(TypeError):
            SystemComponentUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnregistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentUnregistered = SystemComponentUnregistered.__init_from_bytes__(self.systemComponentUnregistered.to_bytes())
        assert isinstance(createdSystemComponentUnregistered, SystemComponentUnregistered)
        assert createdSystemComponentUnregistered == self.systemComponentUnregistered

        with self.assertRaises(TypeError):
            SystemComponentUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentUnregistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentUnregistered, attributeName, newValue)
            assert getattr(self.systemComponentUnregistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentUnregistered, attributeName, badValue)
            assert getattr(self.systemComponentUnregistered, attributeName) == newValue

            self.systemComponentUnregistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentUnregistered, attributeName, newValue)
            self.systemComponentUnregistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentUnregistered.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentUnregistered, attributeName)
            setattr(self.systemComponentUnregistered, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentUnregistered, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentUnregistered.check_attributes_conformity() == False
            assert self.systemComponentUnregistered.isConform == False
            assert str(self.systemComponentUnregistered) == NOT_CONFORM_TEXT

            setattr(self.systemComponentUnregistered, f"_{attributeName}", value)
            assert getattr(self.systemComponentUnregistered, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentUnregistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentUnregistered.set_target_from_instance(source) == True
        assert self.systemComponentUnregistered.targetId == 55
        assert self.systemComponentUnregistered.targetClassUuid == source.uuid
        assert self.systemComponentUnregistered.targetClassName == source.className
        assert self.systemComponentUnregistered.targetClassId == 12
        assert self.systemComponentUnregistered.targetClassCode == 0x120
        assert self.systemComponentUnregistered.targetComponentName == source.componentName
        assert self.systemComponentUnregistered.targetComponentType == source.componentType
        assert self.systemComponentUnregistered.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnregistered.set_target_from_instance(badSource) == False
        assert self.systemComponentUnregistered.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnregistered.set_target_from_instance(source) == False

        self.systemComponentUnregistered.lock()
        assert self.systemComponentUnregistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentUnregistered.set_target_from_component(source) == True
        assert self.systemComponentUnregistered.targetId == 55
        assert self.systemComponentUnregistered.targetClassUuid == source.uuid
        assert self.systemComponentUnregistered.targetClassName == source.className
        assert self.systemComponentUnregistered.targetClassId == 12
        assert self.systemComponentUnregistered.targetClassCode == 0x120
        assert self.systemComponentUnregistered.targetComponentName == source.componentName
        assert self.systemComponentUnregistered.targetComponentType == source.componentType
        assert self.systemComponentUnregistered.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUnregistered.set_target_from_component(badSource) == False
        assert self.systemComponentUnregistered.targetId == 55

        source._componentName = 123
        assert self.systemComponentUnregistered.set_target_from_component(source) == False

        self.systemComponentUnregistered.lock()
        assert self.systemComponentUnregistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentUnregistered.update({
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
        assert self.systemComponentUnregistered.storageName == "new storage"
        assert self.systemComponentUnregistered.storageAction == "loaded"
        assert self.systemComponentUnregistered.targetComponentName == "new component"
        assert self.systemComponentUnregistered.targetComponentType == "soundCard"
        assert self.systemComponentUnregistered.targetSystemId == 8
        assert self.systemComponentUnregistered.targetId == 43
        assert self.systemComponentUnregistered.targetClassUuid == "new-target-uuid"
        assert self.systemComponentUnregistered.targetClassName == "NewTarget"
        assert self.systemComponentUnregistered.targetClassId == 11
        assert self.systemComponentUnregistered.targetClassCode == 257
        assert self.systemComponentUnregistered.description == "updated"

        assert self.systemComponentUnregistered.update({"unknownKey": 1}) == False
        assert self.systemComponentUnregistered.update("not_a_dict") == False
        assert self.systemComponentUnregistered.update({"readOnly": True}) == True
        assert self.systemComponentUnregistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentUnregistered.to_dict()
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
        assert data["checksum"] == self.systemComponentUnregistered.checksum
        assert "checksum" not in self.systemComponentUnregistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentUnregistered(readOnly=False)
        assert target.from_dict(self.systemComponentUnregistered.to_dict()) == True
        assert target == self.systemComponentUnregistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentUnregistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentUnregistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentUnregistered)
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
        assert self.systemComponentUnregistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentUnregistered.uuid == "restored-uuid"
        assert self.systemComponentUnregistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentUnregistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentUnregistered.checksum
        assert self.systemComponentUnregistered.restore_identity({}) == False
        assert self.systemComponentUnregistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentUnregistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentUnregistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentUnregistered.clone()
            assert clone.uuid != self.systemComponentUnregistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentUnregistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentUnregistered = self.build_systemComponentUnregistered(readOnly=True)
        assert lockedSystemComponentUnregistered.unlock() == True
        assert lockedSystemComponentUnregistered.instanceVersion == 2
        assert lockedSystemComponentUnregistered.unlock() == False
        assert lockedSystemComponentUnregistered.instanceVersion == 2
