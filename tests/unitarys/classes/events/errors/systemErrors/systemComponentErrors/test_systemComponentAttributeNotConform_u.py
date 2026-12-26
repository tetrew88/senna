"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAttributeNotConform import *

class Test_systemComponentAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the SystemComponentAttributeNotConform

            attribute:
                systemComponentAttributeNotConform: class to test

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

    def build_systemComponentAttributeNotConform(self, readOnly: bool = False):
        return SystemComponentAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAttributeNotConform",
            event="system component attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAttributeNotConform",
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
            self.systemComponentAttributeNotConform = self.build_systemComponentAttributeNotConform()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAttributeNotConform, SystemComponentAttributeNotConform)
        assert isinstance(self.systemComponentAttributeNotConform, SystemComponentError)
        assert isinstance(self.systemComponentAttributeNotConform, SystemComponentEvent)
        assert isinstance(self.systemComponentAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.systemComponentAttributeNotConform, ClassError)
        assert isinstance(self.systemComponentAttributeNotConform, ClassEvent)
        assert isinstance(self.systemComponentAttributeNotConform, Error)
        assert isinstance(self.systemComponentAttributeNotConform, Event)
        assert isinstance(self.systemComponentAttributeNotConform, MainClass)
        assert isinstance(self.systemComponentAttributeNotConform, Exception)

        assert self.systemComponentAttributeNotConform.id == 1
        assert self.systemComponentAttributeNotConform.attributeName == "description"
        assert self.systemComponentAttributeNotConform.expectedType == "str"
        assert self.systemComponentAttributeNotConform.targetComponentName == "test component"
        assert self.systemComponentAttributeNotConform.targetComponentType == "graphicCard"
        assert self.systemComponentAttributeNotConform.targetSystemId == 7
        assert self.systemComponentAttributeNotConform.targetId == 42
        assert self.systemComponentAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAttributeNotConform.targetClassName == "TestTarget"
        assert self.systemComponentAttributeNotConform.targetClassId == 10
        assert self.systemComponentAttributeNotConform.targetClassCode == 256
        assert self.systemComponentAttributeNotConform.eventType == "systemComponentAttributeNotConform"
        assert self.systemComponentAttributeNotConform.event == "system component attribute not conform"
        assert self.systemComponentAttributeNotConform.classType == "SystemComponentAttributeNotConform"
        assert self.systemComponentAttributeNotConform.className == "SystemComponentAttributeNotConform"
        assert self.systemComponentAttributeNotConform.isConform == True

    def test_creation(self):
        defaultSystemComponentAttributeNotConform = SystemComponentAttributeNotConform()
        assert defaultSystemComponentAttributeNotConform.id == 0
        assert defaultSystemComponentAttributeNotConform.readOnly == True
        assert defaultSystemComponentAttributeNotConform.attributeName == ""
        assert defaultSystemComponentAttributeNotConform.expectedType == ""
        assert defaultSystemComponentAttributeNotConform.targetComponentName == ""
        assert defaultSystemComponentAttributeNotConform.targetComponentType == ""
        assert defaultSystemComponentAttributeNotConform.targetSystemId == 0
        assert defaultSystemComponentAttributeNotConform.targetId == 0
        assert defaultSystemComponentAttributeNotConform.targetClassUuid == ""
        assert defaultSystemComponentAttributeNotConform.targetClassName == ""
        assert defaultSystemComponentAttributeNotConform.targetClassId == 0
        assert defaultSystemComponentAttributeNotConform.targetClassCode == 0
        assert defaultSystemComponentAttributeNotConform.eventType == "systemComponentError"
        assert defaultSystemComponentAttributeNotConform.event == "system component attribute not conform"
        assert defaultSystemComponentAttributeNotConform.eventCode == 422
        assert defaultSystemComponentAttributeNotConform.eventLevel == 2
        assert defaultSystemComponentAttributeNotConform.classType == "SystemComponentAttributeNotConform"
        assert defaultSystemComponentAttributeNotConform.className == "SystemComponentAttributeNotConform"
        assert defaultSystemComponentAttributeNotConform.isConform == True

        with self.assertRaises(SystemComponentAttributeNotConform):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(Error):
            raise defaultSystemComponentAttributeNotConform
        with self.assertRaises(Event):
            raise defaultSystemComponentAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
                SystemComponentAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAttributeNotConform.to_dict()
        createdSystemComponentAttributeNotConform = SystemComponentAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAttributeNotConform, SystemComponentAttributeNotConform)
        assert createdSystemComponentAttributeNotConform == self.systemComponentAttributeNotConform
        assert createdSystemComponentAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAttributeNotConform = SystemComponentAttributeNotConform.__init_from_json__(self.systemComponentAttributeNotConform.to_json())
        assert isinstance(createdSystemComponentAttributeNotConform, SystemComponentAttributeNotConform)
        assert createdSystemComponentAttributeNotConform == self.systemComponentAttributeNotConform

        with self.assertRaises(TypeError):
            SystemComponentAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAttributeNotConform = SystemComponentAttributeNotConform.__init_from_bytes__(self.systemComponentAttributeNotConform.to_bytes())
        assert isinstance(createdSystemComponentAttributeNotConform, SystemComponentAttributeNotConform)
        assert createdSystemComponentAttributeNotConform == self.systemComponentAttributeNotConform

        with self.assertRaises(TypeError):
            SystemComponentAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentAttributeNotConform, attributeName, newValue)
            assert getattr(self.systemComponentAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAttributeNotConform, attributeName, badValue)
            assert getattr(self.systemComponentAttributeNotConform, attributeName) == newValue

            self.systemComponentAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAttributeNotConform, attributeName, newValue)
            self.systemComponentAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentAttributeNotConform, attributeName)
            setattr(self.systemComponentAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAttributeNotConform.check_attributes_conformity() == False
            assert self.systemComponentAttributeNotConform.isConform == False
            assert str(self.systemComponentAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.systemComponentAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemComponentAttributeNotConform.targetId == 55
        assert self.systemComponentAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemComponentAttributeNotConform.targetClassName == source.className
        assert self.systemComponentAttributeNotConform.targetClassId == 12
        assert self.systemComponentAttributeNotConform.targetClassCode == 0x120
        assert self.systemComponentAttributeNotConform.targetComponentName == source.componentName
        assert self.systemComponentAttributeNotConform.targetComponentType == source.componentType
        assert self.systemComponentAttributeNotConform.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.systemComponentAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.systemComponentAttributeNotConform.set_target_from_instance(source) == False

        self.systemComponentAttributeNotConform.lock()
        assert self.systemComponentAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentAttributeNotConform.set_target_from_component(source) == True
        assert self.systemComponentAttributeNotConform.targetId == 55
        assert self.systemComponentAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemComponentAttributeNotConform.targetClassName == source.className
        assert self.systemComponentAttributeNotConform.targetClassId == 12
        assert self.systemComponentAttributeNotConform.targetClassCode == 0x120
        assert self.systemComponentAttributeNotConform.targetComponentName == source.componentName
        assert self.systemComponentAttributeNotConform.targetComponentType == source.componentType
        assert self.systemComponentAttributeNotConform.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAttributeNotConform.set_target_from_component(badSource) == False
        assert self.systemComponentAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.systemComponentAttributeNotConform.set_target_from_component(source) == False

        self.systemComponentAttributeNotConform.lock()
        assert self.systemComponentAttributeNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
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
        assert self.systemComponentAttributeNotConform.attributeName == "tags"
        assert self.systemComponentAttributeNotConform.expectedType == "list"
        assert self.systemComponentAttributeNotConform.targetComponentName == "new component"
        assert self.systemComponentAttributeNotConform.targetComponentType == "soundCard"
        assert self.systemComponentAttributeNotConform.targetSystemId == 8
        assert self.systemComponentAttributeNotConform.targetId == 43
        assert self.systemComponentAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAttributeNotConform.targetClassName == "NewTarget"
        assert self.systemComponentAttributeNotConform.targetClassId == 11
        assert self.systemComponentAttributeNotConform.targetClassCode == 257
        assert self.systemComponentAttributeNotConform.description == "updated"

        assert self.systemComponentAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.systemComponentAttributeNotConform.update("not_a_dict") == False
        assert self.systemComponentAttributeNotConform.update({"readOnly": True}) == True
        assert self.systemComponentAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentAttributeNotConform.checksum
        assert "checksum" not in self.systemComponentAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAttributeNotConform(readOnly=False)
        assert target.from_dict(self.systemComponentAttributeNotConform.to_dict()) == True
        assert target == self.systemComponentAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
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
        assert self.systemComponentAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAttributeNotConform.uuid == "restored-uuid"
        assert self.systemComponentAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAttributeNotConform.checksum
        assert self.systemComponentAttributeNotConform.restore_identity({}) == False
        assert self.systemComponentAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAttributeNotConform.clone()
            assert clone.uuid != self.systemComponentAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAttributeNotConform = self.build_systemComponentAttributeNotConform(readOnly=True)
        assert lockedSystemComponentAttributeNotConform.unlock() == True
        assert lockedSystemComponentAttributeNotConform.instanceVersion == 2
        assert lockedSystemComponentAttributeNotConform.unlock() == False
        assert lockedSystemComponentAttributeNotConform.instanceVersion == 2
