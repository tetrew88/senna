"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentLoaded import *

class Test_systemComponentLoaded_u(unittest.TestCase):
    """
        testing class of the SystemComponentLoaded

            attribute:
                systemComponentLoaded: class to test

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

    def build_systemComponentLoaded(self, readOnly: bool = False):
        return SystemComponentLoaded(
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
            eventType="systemComponentLoaded",
            event="system component loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLoaded",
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
            self.systemComponentLoaded = self.build_systemComponentLoaded()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentLoaded, SystemComponentLoaded)
        assert isinstance(self.systemComponentLoaded, SystemComponentStorageEvent)
        assert isinstance(self.systemComponentLoaded, SystemComponentEvent)
        assert isinstance(self.systemComponentLoaded, ClassStorageEvent)
        assert isinstance(self.systemComponentLoaded, ClassEvent)
        assert isinstance(self.systemComponentLoaded, Event)
        assert isinstance(self.systemComponentLoaded, MainClass)
        assert isinstance(self.systemComponentLoaded, Exception)

        assert self.systemComponentLoaded.id == 1
        assert self.systemComponentLoaded.storageName == "test storage"
        assert self.systemComponentLoaded.storageAction == "saved"
        assert self.systemComponentLoaded.targetComponentName == "test component"
        assert self.systemComponentLoaded.targetComponentType == "graphicCard"
        assert self.systemComponentLoaded.targetSystemId == 7
        assert self.systemComponentLoaded.targetId == 42
        assert self.systemComponentLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentLoaded.targetClassName == "TestTarget"
        assert self.systemComponentLoaded.targetClassId == 10
        assert self.systemComponentLoaded.targetClassCode == 256
        assert self.systemComponentLoaded.eventType == "systemComponentLoaded"
        assert self.systemComponentLoaded.event == "system component loaded"
        assert self.systemComponentLoaded.classType == "SystemComponentLoaded"
        assert self.systemComponentLoaded.className == "SystemComponentLoaded"
        assert self.systemComponentLoaded.isConform == True

    def test_creation(self):
        defaultSystemComponentLoaded = SystemComponentLoaded()
        assert defaultSystemComponentLoaded.id == 0
        assert defaultSystemComponentLoaded.readOnly == True
        assert defaultSystemComponentLoaded.storageName == ""
        assert defaultSystemComponentLoaded.storageAction == "load"
        assert defaultSystemComponentLoaded.targetComponentName == ""
        assert defaultSystemComponentLoaded.targetComponentType == ""
        assert defaultSystemComponentLoaded.targetSystemId == 0
        assert defaultSystemComponentLoaded.targetId == 0
        assert defaultSystemComponentLoaded.targetClassUuid == ""
        assert defaultSystemComponentLoaded.targetClassName == ""
        assert defaultSystemComponentLoaded.targetClassId == 0
        assert defaultSystemComponentLoaded.targetClassCode == 0
        assert defaultSystemComponentLoaded.eventType == "systemComponentStorageEvent"
        assert defaultSystemComponentLoaded.event == "system component loaded"
        assert defaultSystemComponentLoaded.eventCode == 0
        assert defaultSystemComponentLoaded.eventLevel == 0
        assert defaultSystemComponentLoaded.classType == "SystemComponentLoaded"
        assert defaultSystemComponentLoaded.className == "SystemComponentLoaded"
        assert defaultSystemComponentLoaded.isConform == True

        with self.assertRaises(SystemComponentLoaded):
            raise defaultSystemComponentLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemComponentLoaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentLoaded
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentLoaded
        with self.assertRaises(Event):
            raise defaultSystemComponentLoaded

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
                SystemComponentLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentLoaded.to_dict()
        createdSystemComponentLoaded = SystemComponentLoaded.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentLoaded, SystemComponentLoaded)
        assert createdSystemComponentLoaded == self.systemComponentLoaded
        assert createdSystemComponentLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentLoaded = SystemComponentLoaded.__init_from_json__(self.systemComponentLoaded.to_json())
        assert isinstance(createdSystemComponentLoaded, SystemComponentLoaded)
        assert createdSystemComponentLoaded == self.systemComponentLoaded

        with self.assertRaises(TypeError):
            SystemComponentLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentLoaded = SystemComponentLoaded.__init_from_bytes__(self.systemComponentLoaded.to_bytes())
        assert isinstance(createdSystemComponentLoaded, SystemComponentLoaded)
        assert createdSystemComponentLoaded == self.systemComponentLoaded

        with self.assertRaises(TypeError):
            SystemComponentLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentLoaded, attributeName, newValue)
            assert getattr(self.systemComponentLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentLoaded, attributeName, badValue)
            assert getattr(self.systemComponentLoaded, attributeName) == newValue

            self.systemComponentLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentLoaded, attributeName, newValue)
            self.systemComponentLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentLoaded.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentLoaded, attributeName)
            setattr(self.systemComponentLoaded, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentLoaded, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentLoaded.check_attributes_conformity() == False
            assert self.systemComponentLoaded.isConform == False
            assert str(self.systemComponentLoaded) == NOT_CONFORM_TEXT

            setattr(self.systemComponentLoaded, f"_{attributeName}", value)
            assert getattr(self.systemComponentLoaded, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentLoaded.set_target_from_instance(source) == True
        assert self.systemComponentLoaded.targetId == 55
        assert self.systemComponentLoaded.targetClassUuid == source.uuid
        assert self.systemComponentLoaded.targetClassName == source.className
        assert self.systemComponentLoaded.targetClassId == 12
        assert self.systemComponentLoaded.targetClassCode == 0x120
        assert self.systemComponentLoaded.targetComponentName == source.componentName
        assert self.systemComponentLoaded.targetComponentType == source.componentType
        assert self.systemComponentLoaded.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLoaded.set_target_from_instance(badSource) == False
        assert self.systemComponentLoaded.targetId == 55

        source._componentName = 123
        assert self.systemComponentLoaded.set_target_from_instance(source) == False

        self.systemComponentLoaded.lock()
        assert self.systemComponentLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentLoaded.set_target_from_component(source) == True
        assert self.systemComponentLoaded.targetId == 55
        assert self.systemComponentLoaded.targetClassUuid == source.uuid
        assert self.systemComponentLoaded.targetClassName == source.className
        assert self.systemComponentLoaded.targetClassId == 12
        assert self.systemComponentLoaded.targetClassCode == 0x120
        assert self.systemComponentLoaded.targetComponentName == source.componentName
        assert self.systemComponentLoaded.targetComponentType == source.componentType
        assert self.systemComponentLoaded.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentLoaded.set_target_from_component(badSource) == False
        assert self.systemComponentLoaded.targetId == 55

        source._componentName = 123
        assert self.systemComponentLoaded.set_target_from_component(source) == False

        self.systemComponentLoaded.lock()
        assert self.systemComponentLoaded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentLoaded.update({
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
        assert self.systemComponentLoaded.storageName == "new storage"
        assert self.systemComponentLoaded.storageAction == "loaded"
        assert self.systemComponentLoaded.targetComponentName == "new component"
        assert self.systemComponentLoaded.targetComponentType == "soundCard"
        assert self.systemComponentLoaded.targetSystemId == 8
        assert self.systemComponentLoaded.targetId == 43
        assert self.systemComponentLoaded.targetClassUuid == "new-target-uuid"
        assert self.systemComponentLoaded.targetClassName == "NewTarget"
        assert self.systemComponentLoaded.targetClassId == 11
        assert self.systemComponentLoaded.targetClassCode == 257
        assert self.systemComponentLoaded.description == "updated"

        assert self.systemComponentLoaded.update({"unknownKey": 1}) == False
        assert self.systemComponentLoaded.update("not_a_dict") == False
        assert self.systemComponentLoaded.update({"readOnly": True}) == True
        assert self.systemComponentLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentLoaded.to_dict()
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
        assert data["checksum"] == self.systemComponentLoaded.checksum
        assert "checksum" not in self.systemComponentLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentLoaded(readOnly=False)
        assert target.from_dict(self.systemComponentLoaded.to_dict()) == True
        assert target == self.systemComponentLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentLoaded)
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
        assert self.systemComponentLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentLoaded.uuid == "restored-uuid"
        assert self.systemComponentLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentLoaded.checksum
        assert self.systemComponentLoaded.restore_identity({}) == False
        assert self.systemComponentLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentLoaded.clone()
            assert clone.uuid != self.systemComponentLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentLoaded = self.build_systemComponentLoaded(readOnly=True)
        assert lockedSystemComponentLoaded.unlock() == True
        assert lockedSystemComponentLoaded.instanceVersion == 2
        assert lockedSystemComponentLoaded.unlock() == False
        assert lockedSystemComponentLoaded.instanceVersion == 2
