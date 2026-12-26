"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerialized import *

class Test_systemComponentSerialized_u(unittest.TestCase):
    """
        testing class of the SystemComponentSerialized

            attribute:
                systemComponentSerialized: class to test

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

    def build_systemComponentSerialized(self, readOnly: bool = False):
        return SystemComponentSerialized(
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
            eventType="systemComponentSerialized",
            event="system component serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerialized",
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
            self.systemComponentSerialized = self.build_systemComponentSerialized()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentSerialized, SystemComponentSerialized)
        assert isinstance(self.systemComponentSerialized, SystemComponentSerializationEvent)
        assert isinstance(self.systemComponentSerialized, SystemComponentEvent)
        assert isinstance(self.systemComponentSerialized, ClassSerializationEvent)
        assert isinstance(self.systemComponentSerialized, ClassEvent)
        assert isinstance(self.systemComponentSerialized, Event)
        assert isinstance(self.systemComponentSerialized, MainClass)
        assert isinstance(self.systemComponentSerialized, Exception)

        assert self.systemComponentSerialized.id == 1
        assert self.systemComponentSerialized.serializationFormat == "json"
        assert self.systemComponentSerialized.targetComponentName == "test component"
        assert self.systemComponentSerialized.targetComponentType == "graphicCard"
        assert self.systemComponentSerialized.targetSystemId == 7
        assert self.systemComponentSerialized.targetId == 42
        assert self.systemComponentSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentSerialized.targetClassName == "TestTarget"
        assert self.systemComponentSerialized.targetClassId == 10
        assert self.systemComponentSerialized.targetClassCode == 256
        assert self.systemComponentSerialized.eventType == "systemComponentSerialized"
        assert self.systemComponentSerialized.event == "system component serialized"
        assert self.systemComponentSerialized.classType == "SystemComponentSerialized"
        assert self.systemComponentSerialized.className == "SystemComponentSerialized"
        assert self.systemComponentSerialized.isConform == True

    def test_creation(self):
        defaultSystemComponentSerialized = SystemComponentSerialized()
        assert defaultSystemComponentSerialized.id == 0
        assert defaultSystemComponentSerialized.readOnly == True
        assert defaultSystemComponentSerialized.serializationFormat == "json"
        assert defaultSystemComponentSerialized.targetComponentName == ""
        assert defaultSystemComponentSerialized.targetComponentType == ""
        assert defaultSystemComponentSerialized.targetSystemId == 0
        assert defaultSystemComponentSerialized.targetId == 0
        assert defaultSystemComponentSerialized.targetClassUuid == ""
        assert defaultSystemComponentSerialized.targetClassName == ""
        assert defaultSystemComponentSerialized.targetClassId == 0
        assert defaultSystemComponentSerialized.targetClassCode == 0
        assert defaultSystemComponentSerialized.eventType == "systemComponentSerializationEvent"
        assert defaultSystemComponentSerialized.event == "system component serialized"
        assert defaultSystemComponentSerialized.eventCode == 0
        assert defaultSystemComponentSerialized.eventLevel == 0
        assert defaultSystemComponentSerialized.classType == "SystemComponentSerialized"
        assert defaultSystemComponentSerialized.className == "SystemComponentSerialized"
        assert defaultSystemComponentSerialized.isConform == True

        with self.assertRaises(SystemComponentSerialized):
            raise defaultSystemComponentSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemComponentSerialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemComponentSerialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentSerialized
        with self.assertRaises(Event):
            raise defaultSystemComponentSerialized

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
                SystemComponentSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentSerialized.to_dict()
        createdSystemComponentSerialized = SystemComponentSerialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentSerialized, SystemComponentSerialized)
        assert createdSystemComponentSerialized == self.systemComponentSerialized
        assert createdSystemComponentSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentSerialized = SystemComponentSerialized.__init_from_json__(self.systemComponentSerialized.to_json())
        assert isinstance(createdSystemComponentSerialized, SystemComponentSerialized)
        assert createdSystemComponentSerialized == self.systemComponentSerialized

        with self.assertRaises(TypeError):
            SystemComponentSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentSerialized = SystemComponentSerialized.__init_from_bytes__(self.systemComponentSerialized.to_bytes())
        assert isinstance(createdSystemComponentSerialized, SystemComponentSerialized)
        assert createdSystemComponentSerialized == self.systemComponentSerialized

        with self.assertRaises(TypeError):
            SystemComponentSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentSerialized, attributeName, newValue)
            assert getattr(self.systemComponentSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentSerialized, attributeName, badValue)
            assert getattr(self.systemComponentSerialized, attributeName) == newValue

            self.systemComponentSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentSerialized, attributeName, newValue)
            self.systemComponentSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentSerialized.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentSerialized, attributeName)
            setattr(self.systemComponentSerialized, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentSerialized, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentSerialized.check_attributes_conformity() == False
            assert self.systemComponentSerialized.isConform == False
            assert str(self.systemComponentSerialized) == NOT_CONFORM_TEXT

            setattr(self.systemComponentSerialized, f"_{attributeName}", value)
            assert getattr(self.systemComponentSerialized, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentSerialized.set_target_from_instance(source) == True
        assert self.systemComponentSerialized.targetId == 55
        assert self.systemComponentSerialized.targetClassUuid == source.uuid
        assert self.systemComponentSerialized.targetClassName == source.className
        assert self.systemComponentSerialized.targetClassId == 12
        assert self.systemComponentSerialized.targetClassCode == 0x120
        assert self.systemComponentSerialized.targetComponentName == source.componentName
        assert self.systemComponentSerialized.targetComponentType == source.componentType
        assert self.systemComponentSerialized.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerialized.set_target_from_instance(badSource) == False
        assert self.systemComponentSerialized.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerialized.set_target_from_instance(source) == False

        self.systemComponentSerialized.lock()
        assert self.systemComponentSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentSerialized.set_target_from_component(source) == True
        assert self.systemComponentSerialized.targetId == 55
        assert self.systemComponentSerialized.targetClassUuid == source.uuid
        assert self.systemComponentSerialized.targetClassName == source.className
        assert self.systemComponentSerialized.targetClassId == 12
        assert self.systemComponentSerialized.targetClassCode == 0x120
        assert self.systemComponentSerialized.targetComponentName == source.componentName
        assert self.systemComponentSerialized.targetComponentType == source.componentType
        assert self.systemComponentSerialized.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerialized.set_target_from_component(badSource) == False
        assert self.systemComponentSerialized.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerialized.set_target_from_component(source) == False

        self.systemComponentSerialized.lock()
        assert self.systemComponentSerialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentSerialized.update({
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
        assert self.systemComponentSerialized.serializationFormat == "bytes"
        assert self.systemComponentSerialized.targetComponentName == "new component"
        assert self.systemComponentSerialized.targetComponentType == "soundCard"
        assert self.systemComponentSerialized.targetSystemId == 8
        assert self.systemComponentSerialized.targetId == 43
        assert self.systemComponentSerialized.targetClassUuid == "new-target-uuid"
        assert self.systemComponentSerialized.targetClassName == "NewTarget"
        assert self.systemComponentSerialized.targetClassId == 11
        assert self.systemComponentSerialized.targetClassCode == 257
        assert self.systemComponentSerialized.description == "updated"

        assert self.systemComponentSerialized.update({"unknownKey": 1}) == False
        assert self.systemComponentSerialized.update("not_a_dict") == False
        assert self.systemComponentSerialized.update({"readOnly": True}) == True
        assert self.systemComponentSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentSerialized.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentSerialized.checksum
        assert "checksum" not in self.systemComponentSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentSerialized(readOnly=False)
        assert target.from_dict(self.systemComponentSerialized.to_dict()) == True
        assert target == self.systemComponentSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentSerialized)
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
        assert self.systemComponentSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentSerialized.uuid == "restored-uuid"
        assert self.systemComponentSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentSerialized.checksum
        assert self.systemComponentSerialized.restore_identity({}) == False
        assert self.systemComponentSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentSerialized.clone()
            assert clone.uuid != self.systemComponentSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentSerialized = self.build_systemComponentSerialized(readOnly=True)
        assert lockedSystemComponentSerialized.unlock() == True
        assert lockedSystemComponentSerialized.instanceVersion == 2
        assert lockedSystemComponentSerialized.unlock() == False
        assert lockedSystemComponentSerialized.instanceVersion == 2
