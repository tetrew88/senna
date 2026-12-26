"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentSaved import *

class Test_systemComponentSaved_u(unittest.TestCase):
    """
        testing class of the SystemComponentSaved

            attribute:
                systemComponentSaved: class to test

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

    def build_systemComponentSaved(self, readOnly: bool = False):
        return SystemComponentSaved(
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
            eventType="systemComponentSaved",
            event="system component saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSaved",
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
            self.systemComponentSaved = self.build_systemComponentSaved()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentSaved, SystemComponentSaved)
        assert isinstance(self.systemComponentSaved, SystemComponentStorageEvent)
        assert isinstance(self.systemComponentSaved, SystemComponentEvent)
        assert isinstance(self.systemComponentSaved, ClassStorageEvent)
        assert isinstance(self.systemComponentSaved, ClassEvent)
        assert isinstance(self.systemComponentSaved, Event)
        assert isinstance(self.systemComponentSaved, MainClass)
        assert isinstance(self.systemComponentSaved, Exception)

        assert self.systemComponentSaved.id == 1
        assert self.systemComponentSaved.storageName == "test storage"
        assert self.systemComponentSaved.storageAction == "saved"
        assert self.systemComponentSaved.targetComponentName == "test component"
        assert self.systemComponentSaved.targetComponentType == "graphicCard"
        assert self.systemComponentSaved.targetSystemId == 7
        assert self.systemComponentSaved.targetId == 42
        assert self.systemComponentSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentSaved.targetClassName == "TestTarget"
        assert self.systemComponentSaved.targetClassId == 10
        assert self.systemComponentSaved.targetClassCode == 256
        assert self.systemComponentSaved.eventType == "systemComponentSaved"
        assert self.systemComponentSaved.event == "system component saved"
        assert self.systemComponentSaved.classType == "SystemComponentSaved"
        assert self.systemComponentSaved.className == "SystemComponentSaved"
        assert self.systemComponentSaved.isConform == True

    def test_creation(self):
        defaultSystemComponentSaved = SystemComponentSaved()
        assert defaultSystemComponentSaved.id == 0
        assert defaultSystemComponentSaved.readOnly == True
        assert defaultSystemComponentSaved.storageName == ""
        assert defaultSystemComponentSaved.storageAction == "save"
        assert defaultSystemComponentSaved.targetComponentName == ""
        assert defaultSystemComponentSaved.targetComponentType == ""
        assert defaultSystemComponentSaved.targetSystemId == 0
        assert defaultSystemComponentSaved.targetId == 0
        assert defaultSystemComponentSaved.targetClassUuid == ""
        assert defaultSystemComponentSaved.targetClassName == ""
        assert defaultSystemComponentSaved.targetClassId == 0
        assert defaultSystemComponentSaved.targetClassCode == 0
        assert defaultSystemComponentSaved.eventType == "systemComponentStorageEvent"
        assert defaultSystemComponentSaved.event == "system component saved"
        assert defaultSystemComponentSaved.eventCode == 0
        assert defaultSystemComponentSaved.eventLevel == 0
        assert defaultSystemComponentSaved.classType == "SystemComponentSaved"
        assert defaultSystemComponentSaved.className == "SystemComponentSaved"
        assert defaultSystemComponentSaved.isConform == True

        with self.assertRaises(SystemComponentSaved):
            raise defaultSystemComponentSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemComponentSaved
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemComponentSaved
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentSaved
        with self.assertRaises(Event):
            raise defaultSystemComponentSaved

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
                SystemComponentSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentSaved.to_dict()
        createdSystemComponentSaved = SystemComponentSaved.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentSaved, SystemComponentSaved)
        assert createdSystemComponentSaved == self.systemComponentSaved
        assert createdSystemComponentSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentSaved = SystemComponentSaved.__init_from_json__(self.systemComponentSaved.to_json())
        assert isinstance(createdSystemComponentSaved, SystemComponentSaved)
        assert createdSystemComponentSaved == self.systemComponentSaved

        with self.assertRaises(TypeError):
            SystemComponentSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentSaved = SystemComponentSaved.__init_from_bytes__(self.systemComponentSaved.to_bytes())
        assert isinstance(createdSystemComponentSaved, SystemComponentSaved)
        assert createdSystemComponentSaved == self.systemComponentSaved

        with self.assertRaises(TypeError):
            SystemComponentSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentSaved, attributeName, newValue)
            assert getattr(self.systemComponentSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentSaved, attributeName, badValue)
            assert getattr(self.systemComponentSaved, attributeName) == newValue

            self.systemComponentSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentSaved, attributeName, newValue)
            self.systemComponentSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentSaved.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentSaved, attributeName)
            setattr(self.systemComponentSaved, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentSaved, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentSaved.check_attributes_conformity() == False
            assert self.systemComponentSaved.isConform == False
            assert str(self.systemComponentSaved) == NOT_CONFORM_TEXT

            setattr(self.systemComponentSaved, f"_{attributeName}", value)
            assert getattr(self.systemComponentSaved, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentSaved.set_target_from_instance(source) == True
        assert self.systemComponentSaved.targetId == 55
        assert self.systemComponentSaved.targetClassUuid == source.uuid
        assert self.systemComponentSaved.targetClassName == source.className
        assert self.systemComponentSaved.targetClassId == 12
        assert self.systemComponentSaved.targetClassCode == 0x120
        assert self.systemComponentSaved.targetComponentName == source.componentName
        assert self.systemComponentSaved.targetComponentType == source.componentType
        assert self.systemComponentSaved.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSaved.set_target_from_instance(badSource) == False
        assert self.systemComponentSaved.targetId == 55

        source._componentName = 123
        assert self.systemComponentSaved.set_target_from_instance(source) == False

        self.systemComponentSaved.lock()
        assert self.systemComponentSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentSaved.set_target_from_component(source) == True
        assert self.systemComponentSaved.targetId == 55
        assert self.systemComponentSaved.targetClassUuid == source.uuid
        assert self.systemComponentSaved.targetClassName == source.className
        assert self.systemComponentSaved.targetClassId == 12
        assert self.systemComponentSaved.targetClassCode == 0x120
        assert self.systemComponentSaved.targetComponentName == source.componentName
        assert self.systemComponentSaved.targetComponentType == source.componentType
        assert self.systemComponentSaved.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSaved.set_target_from_component(badSource) == False
        assert self.systemComponentSaved.targetId == 55

        source._componentName = 123
        assert self.systemComponentSaved.set_target_from_component(source) == False

        self.systemComponentSaved.lock()
        assert self.systemComponentSaved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentSaved.update({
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
        assert self.systemComponentSaved.storageName == "new storage"
        assert self.systemComponentSaved.storageAction == "loaded"
        assert self.systemComponentSaved.targetComponentName == "new component"
        assert self.systemComponentSaved.targetComponentType == "soundCard"
        assert self.systemComponentSaved.targetSystemId == 8
        assert self.systemComponentSaved.targetId == 43
        assert self.systemComponentSaved.targetClassUuid == "new-target-uuid"
        assert self.systemComponentSaved.targetClassName == "NewTarget"
        assert self.systemComponentSaved.targetClassId == 11
        assert self.systemComponentSaved.targetClassCode == 257
        assert self.systemComponentSaved.description == "updated"

        assert self.systemComponentSaved.update({"unknownKey": 1}) == False
        assert self.systemComponentSaved.update("not_a_dict") == False
        assert self.systemComponentSaved.update({"readOnly": True}) == True
        assert self.systemComponentSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentSaved.to_dict()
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
        assert data["checksum"] == self.systemComponentSaved.checksum
        assert "checksum" not in self.systemComponentSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentSaved(readOnly=False)
        assert target.from_dict(self.systemComponentSaved.to_dict()) == True
        assert target == self.systemComponentSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentSaved)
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
        assert self.systemComponentSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentSaved.uuid == "restored-uuid"
        assert self.systemComponentSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentSaved.checksum
        assert self.systemComponentSaved.restore_identity({}) == False
        assert self.systemComponentSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentSaved.clone()
            assert clone.uuid != self.systemComponentSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentSaved = self.build_systemComponentSaved(readOnly=True)
        assert lockedSystemComponentSaved.unlock() == True
        assert lockedSystemComponentSaved.instanceVersion == 2
        assert lockedSystemComponentSaved.unlock() == False
        assert lockedSystemComponentSaved.instanceVersion == 2
