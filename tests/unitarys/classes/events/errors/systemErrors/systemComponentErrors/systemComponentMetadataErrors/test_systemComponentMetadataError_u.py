"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.systemComponentMetadataError import *

class Test_systemComponentMetadataError_u(unittest.TestCase):
    """
        testing class of the SystemComponentMetadataError

            attribute:
                systemComponentMetadataError: class to test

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

    def build_systemComponentMetadataError(self, readOnly: bool = False):
        return SystemComponentMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentMetadataError",
            event="system component metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentMetadataError",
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
            self.systemComponentMetadataError = self.build_systemComponentMetadataError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentMetadataError, SystemComponentMetadataError)
        assert isinstance(self.systemComponentMetadataError, SystemComponentError)
        assert isinstance(self.systemComponentMetadataError, SystemComponentEvent)
        assert isinstance(self.systemComponentMetadataError, ClassMetadataError)
        assert isinstance(self.systemComponentMetadataError, ClassMetadataEvent)
        assert isinstance(self.systemComponentMetadataError, ClassError)
        assert isinstance(self.systemComponentMetadataError, ClassEvent)
        assert isinstance(self.systemComponentMetadataError, Error)
        assert isinstance(self.systemComponentMetadataError, Event)
        assert isinstance(self.systemComponentMetadataError, MainClass)
        assert isinstance(self.systemComponentMetadataError, Exception)

        assert self.systemComponentMetadataError.id == 1
        assert self.systemComponentMetadataError.metadataField == "description"
        assert self.systemComponentMetadataError.modifiedKeys == ["description"]
        assert self.systemComponentMetadataError.targetComponentName == "test component"
        assert self.systemComponentMetadataError.targetComponentType == "graphicCard"
        assert self.systemComponentMetadataError.targetSystemId == 7
        assert self.systemComponentMetadataError.targetId == 42
        assert self.systemComponentMetadataError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentMetadataError.targetClassName == "TestTarget"
        assert self.systemComponentMetadataError.targetClassId == 10
        assert self.systemComponentMetadataError.targetClassCode == 256
        assert self.systemComponentMetadataError.eventType == "systemComponentMetadataError"
        assert self.systemComponentMetadataError.event == "system component metadata error"
        assert self.systemComponentMetadataError.classType == "SystemComponentMetadataError"
        assert self.systemComponentMetadataError.className == "SystemComponentMetadataError"
        assert self.systemComponentMetadataError.isConform == True

    def test_creation(self):
        defaultSystemComponentMetadataError = SystemComponentMetadataError()
        assert defaultSystemComponentMetadataError.id == 0
        assert defaultSystemComponentMetadataError.readOnly == True
        assert defaultSystemComponentMetadataError.metadataField == ""
        assert defaultSystemComponentMetadataError.modifiedKeys == []
        assert defaultSystemComponentMetadataError.targetComponentName == ""
        assert defaultSystemComponentMetadataError.targetComponentType == ""
        assert defaultSystemComponentMetadataError.targetSystemId == 0
        assert defaultSystemComponentMetadataError.targetId == 0
        assert defaultSystemComponentMetadataError.targetClassUuid == ""
        assert defaultSystemComponentMetadataError.targetClassName == ""
        assert defaultSystemComponentMetadataError.targetClassId == 0
        assert defaultSystemComponentMetadataError.targetClassCode == 0
        assert defaultSystemComponentMetadataError.eventType == "systemComponentMetadataError"
        assert defaultSystemComponentMetadataError.event == "system component metadata error"
        assert defaultSystemComponentMetadataError.eventCode == 500
        assert defaultSystemComponentMetadataError.eventLevel == 2
        assert defaultSystemComponentMetadataError.classType == "SystemComponentMetadataError"
        assert defaultSystemComponentMetadataError.className == "SystemComponentMetadataError"
        assert defaultSystemComponentMetadataError.isConform == True

        with self.assertRaises(SystemComponentMetadataError):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(ClassMetadataError):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(Error):
            raise defaultSystemComponentMetadataError
        with self.assertRaises(Event):
            raise defaultSystemComponentMetadataError

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                SystemComponentMetadataError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentMetadataError.to_dict()
        createdSystemComponentMetadataError = SystemComponentMetadataError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentMetadataError, SystemComponentMetadataError)
        assert createdSystemComponentMetadataError == self.systemComponentMetadataError
        assert createdSystemComponentMetadataError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentMetadataError = SystemComponentMetadataError.__init_from_json__(self.systemComponentMetadataError.to_json())
        assert isinstance(createdSystemComponentMetadataError, SystemComponentMetadataError)
        assert createdSystemComponentMetadataError == self.systemComponentMetadataError

        with self.assertRaises(TypeError):
            SystemComponentMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentMetadataError = SystemComponentMetadataError.__init_from_bytes__(self.systemComponentMetadataError.to_bytes())
        assert isinstance(createdSystemComponentMetadataError, SystemComponentMetadataError)
        assert createdSystemComponentMetadataError == self.systemComponentMetadataError

        with self.assertRaises(TypeError):
            SystemComponentMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentMetadataError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentMetadataError, attributeName, newValue)
            assert getattr(self.systemComponentMetadataError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentMetadataError, attributeName, badValue)
            assert getattr(self.systemComponentMetadataError, attributeName) == newValue

            self.systemComponentMetadataError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentMetadataError, attributeName, newValue)
            self.systemComponentMetadataError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentMetadataError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentMetadataError, attributeName)
            setattr(self.systemComponentMetadataError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentMetadataError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentMetadataError.check_attributes_conformity() == False
            assert self.systemComponentMetadataError.isConform == False
            assert str(self.systemComponentMetadataError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentMetadataError, f"_{attributeName}", value)
            assert getattr(self.systemComponentMetadataError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentMetadataError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentMetadataError.set_target_from_instance(source) == True
        assert self.systemComponentMetadataError.targetId == 55
        assert self.systemComponentMetadataError.targetClassUuid == source.uuid
        assert self.systemComponentMetadataError.targetClassName == source.className
        assert self.systemComponentMetadataError.targetClassId == 12
        assert self.systemComponentMetadataError.targetClassCode == 0x120
        assert self.systemComponentMetadataError.targetComponentName == source.componentName
        assert self.systemComponentMetadataError.targetComponentType == source.componentType
        assert self.systemComponentMetadataError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentMetadataError.set_target_from_instance(badSource) == False
        assert self.systemComponentMetadataError.targetId == 55

        source._componentName = 123
        assert self.systemComponentMetadataError.set_target_from_instance(source) == False

        self.systemComponentMetadataError.lock()
        assert self.systemComponentMetadataError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentMetadataError.set_target_from_component(source) == True
        assert self.systemComponentMetadataError.targetId == 55
        assert self.systemComponentMetadataError.targetClassUuid == source.uuid
        assert self.systemComponentMetadataError.targetClassName == source.className
        assert self.systemComponentMetadataError.targetClassId == 12
        assert self.systemComponentMetadataError.targetClassCode == 0x120
        assert self.systemComponentMetadataError.targetComponentName == source.componentName
        assert self.systemComponentMetadataError.targetComponentType == source.componentType
        assert self.systemComponentMetadataError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentMetadataError.set_target_from_component(badSource) == False
        assert self.systemComponentMetadataError.targetId == 55

        source._componentName = 123
        assert self.systemComponentMetadataError.set_target_from_component(source) == False

        self.systemComponentMetadataError.lock()
        assert self.systemComponentMetadataError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentMetadataError.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.systemComponentMetadataError.metadataField == "tags"
        assert self.systemComponentMetadataError.modifiedKeys == ["tags"]
        assert self.systemComponentMetadataError.targetComponentName == "new component"
        assert self.systemComponentMetadataError.targetComponentType == "soundCard"
        assert self.systemComponentMetadataError.targetSystemId == 8
        assert self.systemComponentMetadataError.targetId == 43
        assert self.systemComponentMetadataError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentMetadataError.targetClassName == "NewTarget"
        assert self.systemComponentMetadataError.targetClassId == 11
        assert self.systemComponentMetadataError.targetClassCode == 257
        assert self.systemComponentMetadataError.description == "updated"

        assert self.systemComponentMetadataError.update({"unknownKey": 1}) == False
        assert self.systemComponentMetadataError.update("not_a_dict") == False
        assert self.systemComponentMetadataError.update({"readOnly": True}) == True
        assert self.systemComponentMetadataError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentMetadataError.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentMetadataError.checksum
        assert "checksum" not in self.systemComponentMetadataError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentMetadataError(readOnly=False)
        assert target.from_dict(self.systemComponentMetadataError.to_dict()) == True
        assert target == self.systemComponentMetadataError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentMetadataError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentMetadataError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentMetadataError)
        assert "metadataField: description" in text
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
        assert self.systemComponentMetadataError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentMetadataError.uuid == "restored-uuid"
        assert self.systemComponentMetadataError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentMetadataError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentMetadataError.checksum
        assert self.systemComponentMetadataError.restore_identity({}) == False
        assert self.systemComponentMetadataError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentMetadataError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentMetadataError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentMetadataError.clone()
            assert clone.uuid != self.systemComponentMetadataError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentMetadataError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentMetadataError = self.build_systemComponentMetadataError(readOnly=True)
        assert lockedSystemComponentMetadataError.unlock() == True
        assert lockedSystemComponentMetadataError.instanceVersion == 2
        assert lockedSystemComponentMetadataError.unlock() == False
        assert lockedSystemComponentMetadataError.instanceVersion == 2
