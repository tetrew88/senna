"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *

class Test_systemComponentError_u(unittest.TestCase):
    """
        testing class of the SystemComponentError

            attribute:
                systemComponentError: class to test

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

    def build_systemComponentError(self, readOnly: bool = False):
        return SystemComponentError(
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
            eventType="systemComponentError",
            event="system component error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentError",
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
            self.systemComponentError = self.build_systemComponentError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentError, SystemComponentError)
        assert isinstance(self.systemComponentError, ClassError)
        assert isinstance(self.systemComponentError, Error)
        assert isinstance(self.systemComponentError, SystemComponentEvent)
        assert isinstance(self.systemComponentError, ClassEvent)
        assert isinstance(self.systemComponentError, Event)
        assert isinstance(self.systemComponentError, MainClass)
        assert isinstance(self.systemComponentError, Exception)

        assert self.systemComponentError.id == 1
        assert self.systemComponentError.targetComponentName == "test component"
        assert self.systemComponentError.targetComponentType == "graphicCard"
        assert self.systemComponentError.targetSystemId == 7
        assert self.systemComponentError.targetId == 42
        assert self.systemComponentError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentError.targetClassName == "TestTarget"
        assert self.systemComponentError.targetClassId == 10
        assert self.systemComponentError.targetClassCode == 256
        assert self.systemComponentError.eventType == "systemComponentError"
        assert self.systemComponentError.event == "system component error"
        assert self.systemComponentError.classType == "SystemComponentError"
        assert self.systemComponentError.className == "SystemComponentError"
        assert self.systemComponentError.isConform == True

    def test_creation(self):
        defaultSystemComponentError = SystemComponentError()
        assert defaultSystemComponentError.id == 0
        assert defaultSystemComponentError.readOnly == True
        assert defaultSystemComponentError.targetComponentName == ""
        assert defaultSystemComponentError.targetComponentType == ""
        assert defaultSystemComponentError.targetSystemId == 0
        assert defaultSystemComponentError.targetId == 0
        assert defaultSystemComponentError.targetClassUuid == ""
        assert defaultSystemComponentError.targetClassName == ""
        assert defaultSystemComponentError.targetClassId == 0
        assert defaultSystemComponentError.targetClassCode == 0
        assert defaultSystemComponentError.eventType == "systemComponentError"
        assert defaultSystemComponentError.event == "system component error"
        assert defaultSystemComponentError.eventCode == 0
        assert defaultSystemComponentError.eventLevel == 0
        assert defaultSystemComponentError.classType == "SystemComponentError"
        assert defaultSystemComponentError.className == "SystemComponentError"
        assert defaultSystemComponentError.isConform == True

        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentError
        with self.assertRaises(Error):
            raise defaultSystemComponentError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentError
        with self.assertRaises(Event):
            raise defaultSystemComponentError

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
                SystemComponentError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentError.to_dict()
        createdSystemComponentError = SystemComponentError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentError, SystemComponentError)
        assert createdSystemComponentError == self.systemComponentError
        assert createdSystemComponentError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentError = SystemComponentError.__init_from_json__(self.systemComponentError.to_json())
        assert isinstance(createdSystemComponentError, SystemComponentError)
        assert createdSystemComponentError == self.systemComponentError

        with self.assertRaises(TypeError):
            SystemComponentError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentError = SystemComponentError.__init_from_bytes__(self.systemComponentError.to_bytes())
        assert isinstance(createdSystemComponentError, SystemComponentError)
        assert createdSystemComponentError == self.systemComponentError

        with self.assertRaises(TypeError):
            SystemComponentError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentError, attributeName, newValue)
            assert getattr(self.systemComponentError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentError, attributeName, badValue)
            assert getattr(self.systemComponentError, attributeName) == newValue

            self.systemComponentError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentError, attributeName, newValue)
            self.systemComponentError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentError, attributeName)
            setattr(self.systemComponentError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentError.check_attributes_conformity() == False
            assert self.systemComponentError.isConform == False
            assert str(self.systemComponentError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentError, f"_{attributeName}", value)
            assert getattr(self.systemComponentError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentError.set_target_from_instance(source) == True
        assert self.systemComponentError.targetId == 55
        assert self.systemComponentError.targetClassUuid == source.uuid
        assert self.systemComponentError.targetClassName == source.className
        assert self.systemComponentError.targetClassId == 12
        assert self.systemComponentError.targetClassCode == 0x120
        assert self.systemComponentError.targetComponentName == source.componentName
        assert self.systemComponentError.targetComponentType == source.componentType
        assert self.systemComponentError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentError.set_target_from_instance(badSource) == False
        assert self.systemComponentError.targetId == 55

        source._componentName = 123
        assert self.systemComponentError.set_target_from_instance(source) == False

        self.systemComponentError.lock()
        assert self.systemComponentError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentError.set_target_from_component(source) == True
        assert self.systemComponentError.targetId == 55
        assert self.systemComponentError.targetClassUuid == source.uuid
        assert self.systemComponentError.targetClassName == source.className
        assert self.systemComponentError.targetClassId == 12
        assert self.systemComponentError.targetClassCode == 0x120
        assert self.systemComponentError.targetComponentName == source.componentName
        assert self.systemComponentError.targetComponentType == source.componentType
        assert self.systemComponentError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentError.set_target_from_component(badSource) == False
        assert self.systemComponentError.targetId == 55

        source._componentName = 123
        assert self.systemComponentError.set_target_from_component(source) == False

        self.systemComponentError.lock()
        assert self.systemComponentError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentError.update({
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
        assert self.systemComponentError.targetComponentName == "new component"
        assert self.systemComponentError.targetComponentType == "soundCard"
        assert self.systemComponentError.targetSystemId == 8
        assert self.systemComponentError.targetId == 43
        assert self.systemComponentError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentError.targetClassName == "NewTarget"
        assert self.systemComponentError.targetClassId == 11
        assert self.systemComponentError.targetClassCode == 257
        assert self.systemComponentError.description == "updated"

        assert self.systemComponentError.update({"unknownKey": 1}) == False
        assert self.systemComponentError.update("not_a_dict") == False
        assert self.systemComponentError.update({"readOnly": True}) == True
        assert self.systemComponentError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentError.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentError.checksum
        assert "checksum" not in self.systemComponentError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentError(readOnly=False)
        assert target.from_dict(self.systemComponentError.to_dict()) == True
        assert target == self.systemComponentError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentError)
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
        assert self.systemComponentError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentError.uuid == "restored-uuid"
        assert self.systemComponentError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentError.checksum
        assert self.systemComponentError.restore_identity({}) == False
        assert self.systemComponentError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentError.clone()
            assert clone.uuid != self.systemComponentError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentError = self.build_systemComponentError(readOnly=True)
        assert lockedSystemComponentError.unlock() == True
        assert lockedSystemComponentError.instanceVersion == 2
        assert lockedSystemComponentError.unlock() == False
        assert lockedSystemComponentError.instanceVersion == 2
