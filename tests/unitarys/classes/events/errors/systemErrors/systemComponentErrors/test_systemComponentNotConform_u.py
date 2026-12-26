"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentNotConform import *

class Test_systemComponentNotConform_u(unittest.TestCase):
    """
        testing class of the SystemComponentNotConform

            attribute:
                systemComponentNotConform: class to test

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

    def build_systemComponentNotConform(self, readOnly: bool = False):
        return SystemComponentNotConform(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentNotConform",
            event="system component not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentNotConform",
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
            self.systemComponentNotConform = self.build_systemComponentNotConform()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentNotConform, SystemComponentNotConform)
        assert isinstance(self.systemComponentNotConform, SystemComponentError)
        assert isinstance(self.systemComponentNotConform, SystemComponentEvent)
        assert isinstance(self.systemComponentNotConform, ClassNotConform)
        assert isinstance(self.systemComponentNotConform, ClassError)
        assert isinstance(self.systemComponentNotConform, ClassEvent)
        assert isinstance(self.systemComponentNotConform, Error)
        assert isinstance(self.systemComponentNotConform, Event)
        assert isinstance(self.systemComponentNotConform, MainClass)
        assert isinstance(self.systemComponentNotConform, Exception)

        assert self.systemComponentNotConform.id == 1
        assert self.systemComponentNotConform.targetComponentName == "test component"
        assert self.systemComponentNotConform.targetComponentType == "graphicCard"
        assert self.systemComponentNotConform.targetSystemId == 7
        assert self.systemComponentNotConform.targetId == 42
        assert self.systemComponentNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentNotConform.targetClassName == "TestTarget"
        assert self.systemComponentNotConform.targetClassId == 10
        assert self.systemComponentNotConform.targetClassCode == 256
        assert self.systemComponentNotConform.eventType == "systemComponentNotConform"
        assert self.systemComponentNotConform.event == "system component not conform"
        assert self.systemComponentNotConform.classType == "SystemComponentNotConform"
        assert self.systemComponentNotConform.className == "SystemComponentNotConform"
        assert self.systemComponentNotConform.isConform == True

    def test_creation(self):
        defaultSystemComponentNotConform = SystemComponentNotConform()
        assert defaultSystemComponentNotConform.id == 0
        assert defaultSystemComponentNotConform.readOnly == True
        assert defaultSystemComponentNotConform.targetComponentName == ""
        assert defaultSystemComponentNotConform.targetComponentType == ""
        assert defaultSystemComponentNotConform.targetSystemId == 0
        assert defaultSystemComponentNotConform.targetId == 0
        assert defaultSystemComponentNotConform.targetClassUuid == ""
        assert defaultSystemComponentNotConform.targetClassName == ""
        assert defaultSystemComponentNotConform.targetClassId == 0
        assert defaultSystemComponentNotConform.targetClassCode == 0
        assert defaultSystemComponentNotConform.eventType == "systemComponentError"
        assert defaultSystemComponentNotConform.event == "system component not conform"
        assert defaultSystemComponentNotConform.eventCode == 422
        assert defaultSystemComponentNotConform.eventLevel == 3
        assert defaultSystemComponentNotConform.classType == "SystemComponentNotConform"
        assert defaultSystemComponentNotConform.className == "SystemComponentNotConform"
        assert defaultSystemComponentNotConform.isConform == True

        with self.assertRaises(SystemComponentNotConform):
            raise defaultSystemComponentNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultSystemComponentNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemComponentNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentNotConform
        with self.assertRaises(Error):
            raise defaultSystemComponentNotConform
        with self.assertRaises(Event):
            raise defaultSystemComponentNotConform

        for attributeName, badValue in [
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
                SystemComponentNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentNotConform.to_dict()
        createdSystemComponentNotConform = SystemComponentNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentNotConform, SystemComponentNotConform)
        assert createdSystemComponentNotConform == self.systemComponentNotConform
        assert createdSystemComponentNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentNotConform = SystemComponentNotConform.__init_from_json__(self.systemComponentNotConform.to_json())
        assert isinstance(createdSystemComponentNotConform, SystemComponentNotConform)
        assert createdSystemComponentNotConform == self.systemComponentNotConform

        with self.assertRaises(TypeError):
            SystemComponentNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentNotConform = SystemComponentNotConform.__init_from_bytes__(self.systemComponentNotConform.to_bytes())
        assert isinstance(createdSystemComponentNotConform, SystemComponentNotConform)
        assert createdSystemComponentNotConform == self.systemComponentNotConform

        with self.assertRaises(TypeError):
            SystemComponentNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentNotConform, attributeName, newValue)
            assert getattr(self.systemComponentNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentNotConform, attributeName, badValue)
            assert getattr(self.systemComponentNotConform, attributeName) == newValue

            self.systemComponentNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentNotConform, attributeName, newValue)
            self.systemComponentNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentNotConform, attributeName)
            setattr(self.systemComponentNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentNotConform.check_attributes_conformity() == False
            assert self.systemComponentNotConform.isConform == False
            assert str(self.systemComponentNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemComponentNotConform, f"_{attributeName}", value)
            assert getattr(self.systemComponentNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentNotConform.set_target_from_instance(source) == True
        assert self.systemComponentNotConform.targetId == 55
        assert self.systemComponentNotConform.targetClassUuid == source.uuid
        assert self.systemComponentNotConform.targetClassName == source.className
        assert self.systemComponentNotConform.targetClassId == 12
        assert self.systemComponentNotConform.targetClassCode == 0x120
        assert self.systemComponentNotConform.targetComponentName == source.componentName
        assert self.systemComponentNotConform.targetComponentType == source.componentType
        assert self.systemComponentNotConform.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentNotConform.set_target_from_instance(badSource) == False
        assert self.systemComponentNotConform.targetId == 55

        source._componentName = 123
        assert self.systemComponentNotConform.set_target_from_instance(source) == False

        self.systemComponentNotConform.lock()
        assert self.systemComponentNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentNotConform.set_target_from_component(source) == True
        assert self.systemComponentNotConform.targetId == 55
        assert self.systemComponentNotConform.targetClassUuid == source.uuid
        assert self.systemComponentNotConform.targetClassName == source.className
        assert self.systemComponentNotConform.targetClassId == 12
        assert self.systemComponentNotConform.targetClassCode == 0x120
        assert self.systemComponentNotConform.targetComponentName == source.componentName
        assert self.systemComponentNotConform.targetComponentType == source.componentType
        assert self.systemComponentNotConform.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentNotConform.set_target_from_component(badSource) == False
        assert self.systemComponentNotConform.targetId == 55

        source._componentName = 123
        assert self.systemComponentNotConform.set_target_from_component(source) == False

        self.systemComponentNotConform.lock()
        assert self.systemComponentNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentNotConform.update({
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
        assert self.systemComponentNotConform.targetComponentName == "new component"
        assert self.systemComponentNotConform.targetComponentType == "soundCard"
        assert self.systemComponentNotConform.targetSystemId == 8
        assert self.systemComponentNotConform.targetId == 43
        assert self.systemComponentNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemComponentNotConform.targetClassName == "NewTarget"
        assert self.systemComponentNotConform.targetClassId == 11
        assert self.systemComponentNotConform.targetClassCode == 257
        assert self.systemComponentNotConform.description == "updated"

        assert self.systemComponentNotConform.update({"unknownKey": 1}) == False
        assert self.systemComponentNotConform.update("not_a_dict") == False
        assert self.systemComponentNotConform.update({"readOnly": True}) == True
        assert self.systemComponentNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentNotConform.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentNotConform.checksum
        assert "checksum" not in self.systemComponentNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentNotConform(readOnly=False)
        assert target.from_dict(self.systemComponentNotConform.to_dict()) == True
        assert target == self.systemComponentNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentNotConform)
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
        assert self.systemComponentNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentNotConform.uuid == "restored-uuid"
        assert self.systemComponentNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentNotConform.checksum
        assert self.systemComponentNotConform.restore_identity({}) == False
        assert self.systemComponentNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentNotConform.clone()
            assert clone.uuid != self.systemComponentNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentNotConform = self.build_systemComponentNotConform(readOnly=True)
        assert lockedSystemComponentNotConform.unlock() == True
        assert lockedSystemComponentNotConform.instanceVersion == 2
        assert lockedSystemComponentNotConform.unlock() == False
        assert lockedSystemComponentNotConform.instanceVersion == 2
