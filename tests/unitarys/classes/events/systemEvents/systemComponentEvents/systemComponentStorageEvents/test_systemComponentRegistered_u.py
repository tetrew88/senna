"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentRegistered import *

class Test_systemComponentRegistered_u(unittest.TestCase):
    """
        testing class of the SystemComponentRegistered

            attribute:
                systemComponentRegistered: class to test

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

    def build_systemComponentRegistered(self, readOnly: bool = False):
        return SystemComponentRegistered(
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
            eventType="systemComponentRegistered",
            event="system component registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentRegistered",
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
            self.systemComponentRegistered = self.build_systemComponentRegistered()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentRegistered, SystemComponentRegistered)
        assert isinstance(self.systemComponentRegistered, SystemComponentStorageEvent)
        assert isinstance(self.systemComponentRegistered, SystemComponentEvent)
        assert isinstance(self.systemComponentRegistered, ClassStorageEvent)
        assert isinstance(self.systemComponentRegistered, ClassEvent)
        assert isinstance(self.systemComponentRegistered, Event)
        assert isinstance(self.systemComponentRegistered, MainClass)
        assert isinstance(self.systemComponentRegistered, Exception)

        assert self.systemComponentRegistered.id == 1
        assert self.systemComponentRegistered.storageName == "test storage"
        assert self.systemComponentRegistered.storageAction == "saved"
        assert self.systemComponentRegistered.targetComponentName == "test component"
        assert self.systemComponentRegistered.targetComponentType == "graphicCard"
        assert self.systemComponentRegistered.targetSystemId == 7
        assert self.systemComponentRegistered.targetId == 42
        assert self.systemComponentRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentRegistered.targetClassName == "TestTarget"
        assert self.systemComponentRegistered.targetClassId == 10
        assert self.systemComponentRegistered.targetClassCode == 256
        assert self.systemComponentRegistered.eventType == "systemComponentRegistered"
        assert self.systemComponentRegistered.event == "system component registered"
        assert self.systemComponentRegistered.classType == "SystemComponentRegistered"
        assert self.systemComponentRegistered.className == "SystemComponentRegistered"
        assert self.systemComponentRegistered.isConform == True

    def test_creation(self):
        defaultSystemComponentRegistered = SystemComponentRegistered()
        assert defaultSystemComponentRegistered.id == 0
        assert defaultSystemComponentRegistered.readOnly == True
        assert defaultSystemComponentRegistered.storageName == ""
        assert defaultSystemComponentRegistered.storageAction == "register"
        assert defaultSystemComponentRegistered.targetComponentName == ""
        assert defaultSystemComponentRegistered.targetComponentType == ""
        assert defaultSystemComponentRegistered.targetSystemId == 0
        assert defaultSystemComponentRegistered.targetId == 0
        assert defaultSystemComponentRegistered.targetClassUuid == ""
        assert defaultSystemComponentRegistered.targetClassName == ""
        assert defaultSystemComponentRegistered.targetClassId == 0
        assert defaultSystemComponentRegistered.targetClassCode == 0
        assert defaultSystemComponentRegistered.eventType == "systemComponentStorageEvent"
        assert defaultSystemComponentRegistered.event == "system component registered"
        assert defaultSystemComponentRegistered.eventCode == 0
        assert defaultSystemComponentRegistered.eventLevel == 0
        assert defaultSystemComponentRegistered.classType == "SystemComponentRegistered"
        assert defaultSystemComponentRegistered.className == "SystemComponentRegistered"
        assert defaultSystemComponentRegistered.isConform == True

        with self.assertRaises(SystemComponentRegistered):
            raise defaultSystemComponentRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemComponentRegistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentRegistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentRegistered
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentRegistered
        with self.assertRaises(Event):
            raise defaultSystemComponentRegistered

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
                SystemComponentRegistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentRegistered.to_dict()
        createdSystemComponentRegistered = SystemComponentRegistered.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentRegistered, SystemComponentRegistered)
        assert createdSystemComponentRegistered == self.systemComponentRegistered
        assert createdSystemComponentRegistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentRegistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentRegistered = SystemComponentRegistered.__init_from_json__(self.systemComponentRegistered.to_json())
        assert isinstance(createdSystemComponentRegistered, SystemComponentRegistered)
        assert createdSystemComponentRegistered == self.systemComponentRegistered

        with self.assertRaises(TypeError):
            SystemComponentRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentRegistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentRegistered = SystemComponentRegistered.__init_from_bytes__(self.systemComponentRegistered.to_bytes())
        assert isinstance(createdSystemComponentRegistered, SystemComponentRegistered)
        assert createdSystemComponentRegistered == self.systemComponentRegistered

        with self.assertRaises(TypeError):
            SystemComponentRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentRegistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentRegistered, attributeName, newValue)
            assert getattr(self.systemComponentRegistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentRegistered, attributeName, badValue)
            assert getattr(self.systemComponentRegistered, attributeName) == newValue

            self.systemComponentRegistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentRegistered, attributeName, newValue)
            self.systemComponentRegistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentRegistered.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentRegistered, attributeName)
            setattr(self.systemComponentRegistered, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentRegistered, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentRegistered.check_attributes_conformity() == False
            assert self.systemComponentRegistered.isConform == False
            assert str(self.systemComponentRegistered) == NOT_CONFORM_TEXT

            setattr(self.systemComponentRegistered, f"_{attributeName}", value)
            assert getattr(self.systemComponentRegistered, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentRegistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentRegistered.set_target_from_instance(source) == True
        assert self.systemComponentRegistered.targetId == 55
        assert self.systemComponentRegistered.targetClassUuid == source.uuid
        assert self.systemComponentRegistered.targetClassName == source.className
        assert self.systemComponentRegistered.targetClassId == 12
        assert self.systemComponentRegistered.targetClassCode == 0x120
        assert self.systemComponentRegistered.targetComponentName == source.componentName
        assert self.systemComponentRegistered.targetComponentType == source.componentType
        assert self.systemComponentRegistered.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentRegistered.set_target_from_instance(badSource) == False
        assert self.systemComponentRegistered.targetId == 55

        source._componentName = 123
        assert self.systemComponentRegistered.set_target_from_instance(source) == False

        self.systemComponentRegistered.lock()
        assert self.systemComponentRegistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentRegistered.set_target_from_component(source) == True
        assert self.systemComponentRegistered.targetId == 55
        assert self.systemComponentRegistered.targetClassUuid == source.uuid
        assert self.systemComponentRegistered.targetClassName == source.className
        assert self.systemComponentRegistered.targetClassId == 12
        assert self.systemComponentRegistered.targetClassCode == 0x120
        assert self.systemComponentRegistered.targetComponentName == source.componentName
        assert self.systemComponentRegistered.targetComponentType == source.componentType
        assert self.systemComponentRegistered.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentRegistered.set_target_from_component(badSource) == False
        assert self.systemComponentRegistered.targetId == 55

        source._componentName = 123
        assert self.systemComponentRegistered.set_target_from_component(source) == False

        self.systemComponentRegistered.lock()
        assert self.systemComponentRegistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentRegistered.update({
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
        assert self.systemComponentRegistered.storageName == "new storage"
        assert self.systemComponentRegistered.storageAction == "loaded"
        assert self.systemComponentRegistered.targetComponentName == "new component"
        assert self.systemComponentRegistered.targetComponentType == "soundCard"
        assert self.systemComponentRegistered.targetSystemId == 8
        assert self.systemComponentRegistered.targetId == 43
        assert self.systemComponentRegistered.targetClassUuid == "new-target-uuid"
        assert self.systemComponentRegistered.targetClassName == "NewTarget"
        assert self.systemComponentRegistered.targetClassId == 11
        assert self.systemComponentRegistered.targetClassCode == 257
        assert self.systemComponentRegistered.description == "updated"

        assert self.systemComponentRegistered.update({"unknownKey": 1}) == False
        assert self.systemComponentRegistered.update("not_a_dict") == False
        assert self.systemComponentRegistered.update({"readOnly": True}) == True
        assert self.systemComponentRegistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentRegistered.to_dict()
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
        assert data["checksum"] == self.systemComponentRegistered.checksum
        assert "checksum" not in self.systemComponentRegistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentRegistered(readOnly=False)
        assert target.from_dict(self.systemComponentRegistered.to_dict()) == True
        assert target == self.systemComponentRegistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentRegistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentRegistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentRegistered)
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
        assert self.systemComponentRegistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentRegistered.uuid == "restored-uuid"
        assert self.systemComponentRegistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentRegistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentRegistered.checksum
        assert self.systemComponentRegistered.restore_identity({}) == False
        assert self.systemComponentRegistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentRegistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentRegistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentRegistered.clone()
            assert clone.uuid != self.systemComponentRegistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentRegistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentRegistered = self.build_systemComponentRegistered(readOnly=True)
        assert lockedSystemComponentRegistered.unlock() == True
        assert lockedSystemComponentRegistered.instanceVersion == 2
        assert lockedSystemComponentRegistered.unlock() == False
        assert lockedSystemComponentRegistered.instanceVersion == 2
