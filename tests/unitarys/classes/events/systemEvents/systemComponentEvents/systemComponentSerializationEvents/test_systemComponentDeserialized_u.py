"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentDeserialized import *

class Test_systemComponentDeserialized_u(unittest.TestCase):
    """
        testing class of the SystemComponentDeserialized

            attribute:
                systemComponentDeserialized: class to test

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

    def build_systemComponentDeserialized(self, readOnly: bool = False):
        return SystemComponentDeserialized(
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
            eventType="systemComponentDeserialized",
            event="system component deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDeserialized",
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
            self.systemComponentDeserialized = self.build_systemComponentDeserialized()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentDeserialized, SystemComponentDeserialized)
        assert isinstance(self.systemComponentDeserialized, SystemComponentSerializationEvent)
        assert isinstance(self.systemComponentDeserialized, SystemComponentEvent)
        assert isinstance(self.systemComponentDeserialized, ClassSerializationEvent)
        assert isinstance(self.systemComponentDeserialized, ClassEvent)
        assert isinstance(self.systemComponentDeserialized, Event)
        assert isinstance(self.systemComponentDeserialized, MainClass)
        assert isinstance(self.systemComponentDeserialized, Exception)

        assert self.systemComponentDeserialized.id == 1
        assert self.systemComponentDeserialized.serializationFormat == "json"
        assert self.systemComponentDeserialized.targetComponentName == "test component"
        assert self.systemComponentDeserialized.targetComponentType == "graphicCard"
        assert self.systemComponentDeserialized.targetSystemId == 7
        assert self.systemComponentDeserialized.targetId == 42
        assert self.systemComponentDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentDeserialized.targetClassName == "TestTarget"
        assert self.systemComponentDeserialized.targetClassId == 10
        assert self.systemComponentDeserialized.targetClassCode == 256
        assert self.systemComponentDeserialized.eventType == "systemComponentDeserialized"
        assert self.systemComponentDeserialized.event == "system component deserialized"
        assert self.systemComponentDeserialized.classType == "SystemComponentDeserialized"
        assert self.systemComponentDeserialized.className == "SystemComponentDeserialized"
        assert self.systemComponentDeserialized.isConform == True

    def test_creation(self):
        defaultSystemComponentDeserialized = SystemComponentDeserialized()
        assert defaultSystemComponentDeserialized.id == 0
        assert defaultSystemComponentDeserialized.readOnly == True
        assert defaultSystemComponentDeserialized.serializationFormat == "json"
        assert defaultSystemComponentDeserialized.targetComponentName == ""
        assert defaultSystemComponentDeserialized.targetComponentType == ""
        assert defaultSystemComponentDeserialized.targetSystemId == 0
        assert defaultSystemComponentDeserialized.targetId == 0
        assert defaultSystemComponentDeserialized.targetClassUuid == ""
        assert defaultSystemComponentDeserialized.targetClassName == ""
        assert defaultSystemComponentDeserialized.targetClassId == 0
        assert defaultSystemComponentDeserialized.targetClassCode == 0
        assert defaultSystemComponentDeserialized.eventType == "systemComponentSerializationEvent"
        assert defaultSystemComponentDeserialized.event == "system component deserialized"
        assert defaultSystemComponentDeserialized.eventCode == 0
        assert defaultSystemComponentDeserialized.eventLevel == 0
        assert defaultSystemComponentDeserialized.classType == "SystemComponentDeserialized"
        assert defaultSystemComponentDeserialized.className == "SystemComponentDeserialized"
        assert defaultSystemComponentDeserialized.isConform == True

        with self.assertRaises(SystemComponentDeserialized):
            raise defaultSystemComponentDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultSystemComponentDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemComponentDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentDeserialized
        with self.assertRaises(Event):
            raise defaultSystemComponentDeserialized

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
                SystemComponentDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentDeserialized.to_dict()
        createdSystemComponentDeserialized = SystemComponentDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentDeserialized, SystemComponentDeserialized)
        assert createdSystemComponentDeserialized == self.systemComponentDeserialized
        assert createdSystemComponentDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentDeserialized = SystemComponentDeserialized.__init_from_json__(self.systemComponentDeserialized.to_json())
        assert isinstance(createdSystemComponentDeserialized, SystemComponentDeserialized)
        assert createdSystemComponentDeserialized == self.systemComponentDeserialized

        with self.assertRaises(TypeError):
            SystemComponentDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentDeserialized = SystemComponentDeserialized.__init_from_bytes__(self.systemComponentDeserialized.to_bytes())
        assert isinstance(createdSystemComponentDeserialized, SystemComponentDeserialized)
        assert createdSystemComponentDeserialized == self.systemComponentDeserialized

        with self.assertRaises(TypeError):
            SystemComponentDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentDeserialized, attributeName, newValue)
            assert getattr(self.systemComponentDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentDeserialized, attributeName, badValue)
            assert getattr(self.systemComponentDeserialized, attributeName) == newValue

            self.systemComponentDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentDeserialized, attributeName, newValue)
            self.systemComponentDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentDeserialized.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentDeserialized, attributeName)
            setattr(self.systemComponentDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentDeserialized.check_attributes_conformity() == False
            assert self.systemComponentDeserialized.isConform == False
            assert str(self.systemComponentDeserialized) == NOT_CONFORM_TEXT

            setattr(self.systemComponentDeserialized, f"_{attributeName}", value)
            assert getattr(self.systemComponentDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentDeserialized.set_target_from_instance(source) == True
        assert self.systemComponentDeserialized.targetId == 55
        assert self.systemComponentDeserialized.targetClassUuid == source.uuid
        assert self.systemComponentDeserialized.targetClassName == source.className
        assert self.systemComponentDeserialized.targetClassId == 12
        assert self.systemComponentDeserialized.targetClassCode == 0x120
        assert self.systemComponentDeserialized.targetComponentName == source.componentName
        assert self.systemComponentDeserialized.targetComponentType == source.componentType
        assert self.systemComponentDeserialized.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDeserialized.set_target_from_instance(badSource) == False
        assert self.systemComponentDeserialized.targetId == 55

        source._componentName = 123
        assert self.systemComponentDeserialized.set_target_from_instance(source) == False

        self.systemComponentDeserialized.lock()
        assert self.systemComponentDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentDeserialized.set_target_from_component(source) == True
        assert self.systemComponentDeserialized.targetId == 55
        assert self.systemComponentDeserialized.targetClassUuid == source.uuid
        assert self.systemComponentDeserialized.targetClassName == source.className
        assert self.systemComponentDeserialized.targetClassId == 12
        assert self.systemComponentDeserialized.targetClassCode == 0x120
        assert self.systemComponentDeserialized.targetComponentName == source.componentName
        assert self.systemComponentDeserialized.targetComponentType == source.componentType
        assert self.systemComponentDeserialized.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDeserialized.set_target_from_component(badSource) == False
        assert self.systemComponentDeserialized.targetId == 55

        source._componentName = 123
        assert self.systemComponentDeserialized.set_target_from_component(source) == False

        self.systemComponentDeserialized.lock()
        assert self.systemComponentDeserialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentDeserialized.update({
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
        assert self.systemComponentDeserialized.serializationFormat == "bytes"
        assert self.systemComponentDeserialized.targetComponentName == "new component"
        assert self.systemComponentDeserialized.targetComponentType == "soundCard"
        assert self.systemComponentDeserialized.targetSystemId == 8
        assert self.systemComponentDeserialized.targetId == 43
        assert self.systemComponentDeserialized.targetClassUuid == "new-target-uuid"
        assert self.systemComponentDeserialized.targetClassName == "NewTarget"
        assert self.systemComponentDeserialized.targetClassId == 11
        assert self.systemComponentDeserialized.targetClassCode == 257
        assert self.systemComponentDeserialized.description == "updated"

        assert self.systemComponentDeserialized.update({"unknownKey": 1}) == False
        assert self.systemComponentDeserialized.update("not_a_dict") == False
        assert self.systemComponentDeserialized.update({"readOnly": True}) == True
        assert self.systemComponentDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentDeserialized.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentDeserialized.checksum
        assert "checksum" not in self.systemComponentDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentDeserialized(readOnly=False)
        assert target.from_dict(self.systemComponentDeserialized.to_dict()) == True
        assert target == self.systemComponentDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentDeserialized)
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
        assert self.systemComponentDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentDeserialized.uuid == "restored-uuid"
        assert self.systemComponentDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentDeserialized.checksum
        assert self.systemComponentDeserialized.restore_identity({}) == False
        assert self.systemComponentDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentDeserialized.clone()
            assert clone.uuid != self.systemComponentDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentDeserialized = self.build_systemComponentDeserialized(readOnly=True)
        assert lockedSystemComponentDeserialized.unlock() == True
        assert lockedSystemComponentDeserialized.instanceVersion == 2
        assert lockedSystemComponentDeserialized.unlock() == False
        assert lockedSystemComponentDeserialized.instanceVersion == 2
