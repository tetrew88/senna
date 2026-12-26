"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.systemComponentSerializationError import *

class Test_systemComponentSerializationError_u(unittest.TestCase):
    """
        testing class of the SystemComponentSerializationError

            attribute:
                systemComponentSerializationError: class to test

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

    def build_systemComponentSerializationError(self, readOnly: bool = False):
        return SystemComponentSerializationError(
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
            eventType="systemComponentSerializationError",
            event="system component serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerializationError",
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
            self.systemComponentSerializationError = self.build_systemComponentSerializationError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentSerializationError, SystemComponentSerializationError)
        assert isinstance(self.systemComponentSerializationError, SystemComponentError)
        assert isinstance(self.systemComponentSerializationError, SystemComponentEvent)
        assert isinstance(self.systemComponentSerializationError, ClassSerializationError)
        assert isinstance(self.systemComponentSerializationError, ClassSerializationEvent)
        assert isinstance(self.systemComponentSerializationError, ClassError)
        assert isinstance(self.systemComponentSerializationError, ClassEvent)
        assert isinstance(self.systemComponentSerializationError, Error)
        assert isinstance(self.systemComponentSerializationError, Event)
        assert isinstance(self.systemComponentSerializationError, MainClass)
        assert isinstance(self.systemComponentSerializationError, Exception)

        assert self.systemComponentSerializationError.id == 1
        assert self.systemComponentSerializationError.serializationFormat == "json"
        assert self.systemComponentSerializationError.targetComponentName == "test component"
        assert self.systemComponentSerializationError.targetComponentType == "graphicCard"
        assert self.systemComponentSerializationError.targetSystemId == 7
        assert self.systemComponentSerializationError.targetId == 42
        assert self.systemComponentSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentSerializationError.targetClassName == "TestTarget"
        assert self.systemComponentSerializationError.targetClassId == 10
        assert self.systemComponentSerializationError.targetClassCode == 256
        assert self.systemComponentSerializationError.eventType == "systemComponentSerializationError"
        assert self.systemComponentSerializationError.event == "system component serialization error"
        assert self.systemComponentSerializationError.classType == "SystemComponentSerializationError"
        assert self.systemComponentSerializationError.className == "SystemComponentSerializationError"
        assert self.systemComponentSerializationError.isConform == True

    def test_creation(self):
        defaultSystemComponentSerializationError = SystemComponentSerializationError()
        assert defaultSystemComponentSerializationError.id == 0
        assert defaultSystemComponentSerializationError.readOnly == True
        assert defaultSystemComponentSerializationError.serializationFormat == "json"
        assert defaultSystemComponentSerializationError.targetComponentName == ""
        assert defaultSystemComponentSerializationError.targetComponentType == ""
        assert defaultSystemComponentSerializationError.targetSystemId == 0
        assert defaultSystemComponentSerializationError.targetId == 0
        assert defaultSystemComponentSerializationError.targetClassUuid == ""
        assert defaultSystemComponentSerializationError.targetClassName == ""
        assert defaultSystemComponentSerializationError.targetClassId == 0
        assert defaultSystemComponentSerializationError.targetClassCode == 0
        assert defaultSystemComponentSerializationError.eventType == "systemComponentSerializationError"
        assert defaultSystemComponentSerializationError.event == "system component serialization error"
        assert defaultSystemComponentSerializationError.eventCode == 500
        assert defaultSystemComponentSerializationError.eventLevel == 2
        assert defaultSystemComponentSerializationError.classType == "SystemComponentSerializationError"
        assert defaultSystemComponentSerializationError.className == "SystemComponentSerializationError"
        assert defaultSystemComponentSerializationError.isConform == True

        with self.assertRaises(SystemComponentSerializationError):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(Error):
            raise defaultSystemComponentSerializationError
        with self.assertRaises(Event):
            raise defaultSystemComponentSerializationError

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
                SystemComponentSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentSerializationError.to_dict()
        createdSystemComponentSerializationError = SystemComponentSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentSerializationError, SystemComponentSerializationError)
        assert createdSystemComponentSerializationError == self.systemComponentSerializationError
        assert createdSystemComponentSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentSerializationError = SystemComponentSerializationError.__init_from_json__(self.systemComponentSerializationError.to_json())
        assert isinstance(createdSystemComponentSerializationError, SystemComponentSerializationError)
        assert createdSystemComponentSerializationError == self.systemComponentSerializationError

        with self.assertRaises(TypeError):
            SystemComponentSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentSerializationError = SystemComponentSerializationError.__init_from_bytes__(self.systemComponentSerializationError.to_bytes())
        assert isinstance(createdSystemComponentSerializationError, SystemComponentSerializationError)
        assert createdSystemComponentSerializationError == self.systemComponentSerializationError

        with self.assertRaises(TypeError):
            SystemComponentSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentSerializationError, attributeName, newValue)
            assert getattr(self.systemComponentSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentSerializationError, attributeName, badValue)
            assert getattr(self.systemComponentSerializationError, attributeName) == newValue

            self.systemComponentSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentSerializationError, attributeName, newValue)
            self.systemComponentSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentSerializationError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentSerializationError, attributeName)
            setattr(self.systemComponentSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentSerializationError.check_attributes_conformity() == False
            assert self.systemComponentSerializationError.isConform == False
            assert str(self.systemComponentSerializationError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentSerializationError, f"_{attributeName}", value)
            assert getattr(self.systemComponentSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentSerializationError.set_target_from_instance(source) == True
        assert self.systemComponentSerializationError.targetId == 55
        assert self.systemComponentSerializationError.targetClassUuid == source.uuid
        assert self.systemComponentSerializationError.targetClassName == source.className
        assert self.systemComponentSerializationError.targetClassId == 12
        assert self.systemComponentSerializationError.targetClassCode == 0x120
        assert self.systemComponentSerializationError.targetComponentName == source.componentName
        assert self.systemComponentSerializationError.targetComponentType == source.componentType
        assert self.systemComponentSerializationError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerializationError.set_target_from_instance(badSource) == False
        assert self.systemComponentSerializationError.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerializationError.set_target_from_instance(source) == False

        self.systemComponentSerializationError.lock()
        assert self.systemComponentSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentSerializationError.set_target_from_component(source) == True
        assert self.systemComponentSerializationError.targetId == 55
        assert self.systemComponentSerializationError.targetClassUuid == source.uuid
        assert self.systemComponentSerializationError.targetClassName == source.className
        assert self.systemComponentSerializationError.targetClassId == 12
        assert self.systemComponentSerializationError.targetClassCode == 0x120
        assert self.systemComponentSerializationError.targetComponentName == source.componentName
        assert self.systemComponentSerializationError.targetComponentType == source.componentType
        assert self.systemComponentSerializationError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentSerializationError.set_target_from_component(badSource) == False
        assert self.systemComponentSerializationError.targetId == 55

        source._componentName = 123
        assert self.systemComponentSerializationError.set_target_from_component(source) == False

        self.systemComponentSerializationError.lock()
        assert self.systemComponentSerializationError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentSerializationError.update({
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
        assert self.systemComponentSerializationError.serializationFormat == "bytes"
        assert self.systemComponentSerializationError.targetComponentName == "new component"
        assert self.systemComponentSerializationError.targetComponentType == "soundCard"
        assert self.systemComponentSerializationError.targetSystemId == 8
        assert self.systemComponentSerializationError.targetId == 43
        assert self.systemComponentSerializationError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentSerializationError.targetClassName == "NewTarget"
        assert self.systemComponentSerializationError.targetClassId == 11
        assert self.systemComponentSerializationError.targetClassCode == 257
        assert self.systemComponentSerializationError.description == "updated"

        assert self.systemComponentSerializationError.update({"unknownKey": 1}) == False
        assert self.systemComponentSerializationError.update("not_a_dict") == False
        assert self.systemComponentSerializationError.update({"readOnly": True}) == True
        assert self.systemComponentSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentSerializationError.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentSerializationError.checksum
        assert "checksum" not in self.systemComponentSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentSerializationError(readOnly=False)
        assert target.from_dict(self.systemComponentSerializationError.to_dict()) == True
        assert target == self.systemComponentSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentSerializationError)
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
        assert self.systemComponentSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentSerializationError.uuid == "restored-uuid"
        assert self.systemComponentSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentSerializationError.checksum
        assert self.systemComponentSerializationError.restore_identity({}) == False
        assert self.systemComponentSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentSerializationError.clone()
            assert clone.uuid != self.systemComponentSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentSerializationError = self.build_systemComponentSerializationError(readOnly=True)
        assert lockedSystemComponentSerializationError.unlock() == True
        assert lockedSystemComponentSerializationError.instanceVersion == 2
        assert lockedSystemComponentSerializationError.unlock() == False
        assert lockedSystemComponentSerializationError.instanceVersion == 2
