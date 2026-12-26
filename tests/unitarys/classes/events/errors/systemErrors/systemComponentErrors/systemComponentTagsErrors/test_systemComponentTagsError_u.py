"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.systemComponentTagsError import *

class Test_systemComponentTagsError_u(unittest.TestCase):
    """
        testing class of the SystemComponentTagsError

            attribute:
                systemComponentTagsError: class to test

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

    def build_systemComponentTagsError(self, readOnly: bool = False):
        return SystemComponentTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagsError",
            event="system component tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsError",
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
            self.systemComponentTagsError = self.build_systemComponentTagsError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTagsError, SystemComponentTagsError)
        assert isinstance(self.systemComponentTagsError, SystemComponentError)
        assert isinstance(self.systemComponentTagsError, SystemComponentEvent)
        assert isinstance(self.systemComponentTagsError, ClassTagsError)
        assert isinstance(self.systemComponentTagsError, ClassTagsEvent)
        assert isinstance(self.systemComponentTagsError, ClassError)
        assert isinstance(self.systemComponentTagsError, ClassEvent)
        assert isinstance(self.systemComponentTagsError, Error)
        assert isinstance(self.systemComponentTagsError, Event)
        assert isinstance(self.systemComponentTagsError, MainClass)
        assert isinstance(self.systemComponentTagsError, Exception)

        assert self.systemComponentTagsError.id == 1
        assert self.systemComponentTagsError.tagAction == "added"
        assert self.systemComponentTagsError.targetTag == "office"
        assert self.systemComponentTagsError.targetComponentName == "test component"
        assert self.systemComponentTagsError.targetComponentType == "graphicCard"
        assert self.systemComponentTagsError.targetSystemId == 7
        assert self.systemComponentTagsError.targetId == 42
        assert self.systemComponentTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTagsError.targetClassName == "TestTarget"
        assert self.systemComponentTagsError.targetClassId == 10
        assert self.systemComponentTagsError.targetClassCode == 256
        assert self.systemComponentTagsError.eventType == "systemComponentTagsError"
        assert self.systemComponentTagsError.event == "system component tags error"
        assert self.systemComponentTagsError.classType == "SystemComponentTagsError"
        assert self.systemComponentTagsError.className == "SystemComponentTagsError"
        assert self.systemComponentTagsError.isConform == True

    def test_creation(self):
        defaultSystemComponentTagsError = SystemComponentTagsError()
        assert defaultSystemComponentTagsError.id == 0
        assert defaultSystemComponentTagsError.readOnly == True
        assert defaultSystemComponentTagsError.tagAction == ""
        assert defaultSystemComponentTagsError.targetTag == ""
        assert defaultSystemComponentTagsError.targetComponentName == ""
        assert defaultSystemComponentTagsError.targetComponentType == ""
        assert defaultSystemComponentTagsError.targetSystemId == 0
        assert defaultSystemComponentTagsError.targetId == 0
        assert defaultSystemComponentTagsError.targetClassUuid == ""
        assert defaultSystemComponentTagsError.targetClassName == ""
        assert defaultSystemComponentTagsError.targetClassId == 0
        assert defaultSystemComponentTagsError.targetClassCode == 0
        assert defaultSystemComponentTagsError.eventType == "systemComponentTagsError"
        assert defaultSystemComponentTagsError.event == "system component tags error"
        assert defaultSystemComponentTagsError.eventCode == 500
        assert defaultSystemComponentTagsError.eventLevel == 2
        assert defaultSystemComponentTagsError.classType == "SystemComponentTagsError"
        assert defaultSystemComponentTagsError.className == "SystemComponentTagsError"
        assert defaultSystemComponentTagsError.isConform == True

        with self.assertRaises(SystemComponentTagsError):
            raise defaultSystemComponentTagsError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentTagsError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultSystemComponentTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemComponentTagsError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentTagsError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTagsError
        with self.assertRaises(Error):
            raise defaultSystemComponentTagsError
        with self.assertRaises(Event):
            raise defaultSystemComponentTagsError

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemComponentTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTagsError.to_dict()
        createdSystemComponentTagsError = SystemComponentTagsError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTagsError, SystemComponentTagsError)
        assert createdSystemComponentTagsError == self.systemComponentTagsError
        assert createdSystemComponentTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTagsError = SystemComponentTagsError.__init_from_json__(self.systemComponentTagsError.to_json())
        assert isinstance(createdSystemComponentTagsError, SystemComponentTagsError)
        assert createdSystemComponentTagsError == self.systemComponentTagsError

        with self.assertRaises(TypeError):
            SystemComponentTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTagsError = SystemComponentTagsError.__init_from_bytes__(self.systemComponentTagsError.to_bytes())
        assert isinstance(createdSystemComponentTagsError, SystemComponentTagsError)
        assert createdSystemComponentTagsError == self.systemComponentTagsError

        with self.assertRaises(TypeError):
            SystemComponentTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentTagsError, attributeName, newValue)
            assert getattr(self.systemComponentTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTagsError, attributeName, badValue)
            assert getattr(self.systemComponentTagsError, attributeName) == newValue

            self.systemComponentTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTagsError, attributeName, newValue)
            self.systemComponentTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTagsError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentTagsError, attributeName)
            setattr(self.systemComponentTagsError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTagsError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTagsError.check_attributes_conformity() == False
            assert self.systemComponentTagsError.isConform == False
            assert str(self.systemComponentTagsError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTagsError, f"_{attributeName}", value)
            assert getattr(self.systemComponentTagsError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTagsError.set_target_from_instance(source) == True
        assert self.systemComponentTagsError.targetId == 55
        assert self.systemComponentTagsError.targetClassUuid == source.uuid
        assert self.systemComponentTagsError.targetClassName == source.className
        assert self.systemComponentTagsError.targetClassId == 12
        assert self.systemComponentTagsError.targetClassCode == 0x120
        assert self.systemComponentTagsError.targetComponentName == source.componentName
        assert self.systemComponentTagsError.targetComponentType == source.componentType
        assert self.systemComponentTagsError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsError.set_target_from_instance(badSource) == False
        assert self.systemComponentTagsError.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsError.set_target_from_instance(source) == False

        self.systemComponentTagsError.lock()
        assert self.systemComponentTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTagsError.set_target_from_component(source) == True
        assert self.systemComponentTagsError.targetId == 55
        assert self.systemComponentTagsError.targetClassUuid == source.uuid
        assert self.systemComponentTagsError.targetClassName == source.className
        assert self.systemComponentTagsError.targetClassId == 12
        assert self.systemComponentTagsError.targetClassCode == 0x120
        assert self.systemComponentTagsError.targetComponentName == source.componentName
        assert self.systemComponentTagsError.targetComponentType == source.componentType
        assert self.systemComponentTagsError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTagsError.set_target_from_component(badSource) == False
        assert self.systemComponentTagsError.targetId == 55

        source._componentName = 123
        assert self.systemComponentTagsError.set_target_from_component(source) == False

        self.systemComponentTagsError.lock()
        assert self.systemComponentTagsError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTagsError.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemComponentTagsError.tagAction == "removed"
        assert self.systemComponentTagsError.targetTag == "home"
        assert self.systemComponentTagsError.targetComponentName == "new component"
        assert self.systemComponentTagsError.targetComponentType == "soundCard"
        assert self.systemComponentTagsError.targetSystemId == 8
        assert self.systemComponentTagsError.targetId == 43
        assert self.systemComponentTagsError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTagsError.targetClassName == "NewTarget"
        assert self.systemComponentTagsError.targetClassId == 11
        assert self.systemComponentTagsError.targetClassCode == 257
        assert self.systemComponentTagsError.description == "updated"

        assert self.systemComponentTagsError.update({"unknownKey": 1}) == False
        assert self.systemComponentTagsError.update("not_a_dict") == False
        assert self.systemComponentTagsError.update({"readOnly": True}) == True
        assert self.systemComponentTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTagsError.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentTagsError.checksum
        assert "checksum" not in self.systemComponentTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTagsError(readOnly=False)
        assert target.from_dict(self.systemComponentTagsError.to_dict()) == True
        assert target == self.systemComponentTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTagsError)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemComponentTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTagsError.uuid == "restored-uuid"
        assert self.systemComponentTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTagsError.checksum
        assert self.systemComponentTagsError.restore_identity({}) == False
        assert self.systemComponentTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTagsError.clone()
            assert clone.uuid != self.systemComponentTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTagsError = self.build_systemComponentTagsError(readOnly=True)
        assert lockedSystemComponentTagsError.unlock() == True
        assert lockedSystemComponentTagsError.instanceVersion == 2
        assert lockedSystemComponentTagsError.unlock() == False
        assert lockedSystemComponentTagsError.instanceVersion == 2
