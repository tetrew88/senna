"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessError import *

class Test_systemComponentAccessError_u(unittest.TestCase):
    """
        testing class of the SystemComponentAccessError

            attribute:
                systemComponentAccessError: class to test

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

    def build_systemComponentAccessError(self, readOnly: bool = False):
        return SystemComponentAccessError(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAccessError",
            event="system component access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessError",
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
            self.systemComponentAccessError = self.build_systemComponentAccessError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAccessError, SystemComponentAccessError)
        assert isinstance(self.systemComponentAccessError, SystemComponentError)
        assert isinstance(self.systemComponentAccessError, SystemComponentEvent)
        assert isinstance(self.systemComponentAccessError, ClassAccessError)
        assert isinstance(self.systemComponentAccessError, ClassAccessEvent)
        assert isinstance(self.systemComponentAccessError, ClassError)
        assert isinstance(self.systemComponentAccessError, ClassEvent)
        assert isinstance(self.systemComponentAccessError, Error)
        assert isinstance(self.systemComponentAccessError, Event)
        assert isinstance(self.systemComponentAccessError, MainClass)
        assert isinstance(self.systemComponentAccessError, Exception)

        assert self.systemComponentAccessError.id == 1
        assert self.systemComponentAccessError.accessorName == "test user"
        assert self.systemComponentAccessError.accessType == "read"
        assert self.systemComponentAccessError.targetComponentName == "test component"
        assert self.systemComponentAccessError.targetComponentType == "graphicCard"
        assert self.systemComponentAccessError.targetSystemId == 7
        assert self.systemComponentAccessError.targetId == 42
        assert self.systemComponentAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAccessError.targetClassName == "TestTarget"
        assert self.systemComponentAccessError.targetClassId == 10
        assert self.systemComponentAccessError.targetClassCode == 256
        assert self.systemComponentAccessError.eventType == "systemComponentAccessError"
        assert self.systemComponentAccessError.event == "system component access error"
        assert self.systemComponentAccessError.classType == "SystemComponentAccessError"
        assert self.systemComponentAccessError.className == "SystemComponentAccessError"
        assert self.systemComponentAccessError.isConform == True

    def test_creation(self):
        defaultSystemComponentAccessError = SystemComponentAccessError()
        assert defaultSystemComponentAccessError.id == 0
        assert defaultSystemComponentAccessError.readOnly == True
        assert defaultSystemComponentAccessError.accessorName == ""
        assert defaultSystemComponentAccessError.accessType == "read"
        assert defaultSystemComponentAccessError.targetComponentName == ""
        assert defaultSystemComponentAccessError.targetComponentType == ""
        assert defaultSystemComponentAccessError.targetSystemId == 0
        assert defaultSystemComponentAccessError.targetId == 0
        assert defaultSystemComponentAccessError.targetClassUuid == ""
        assert defaultSystemComponentAccessError.targetClassName == ""
        assert defaultSystemComponentAccessError.targetClassId == 0
        assert defaultSystemComponentAccessError.targetClassCode == 0
        assert defaultSystemComponentAccessError.eventType == "systemComponentAccessError"
        assert defaultSystemComponentAccessError.event == "system component access error"
        assert defaultSystemComponentAccessError.eventCode == 403
        assert defaultSystemComponentAccessError.eventLevel == 2
        assert defaultSystemComponentAccessError.classType == "SystemComponentAccessError"
        assert defaultSystemComponentAccessError.className == "SystemComponentAccessError"
        assert defaultSystemComponentAccessError.isConform == True

        with self.assertRaises(SystemComponentAccessError):
            raise defaultSystemComponentAccessError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentAccessError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultSystemComponentAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemComponentAccessError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentAccessError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAccessError
        with self.assertRaises(Error):
            raise defaultSystemComponentAccessError
        with self.assertRaises(Event):
            raise defaultSystemComponentAccessError

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                SystemComponentAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAccessError.to_dict()
        createdSystemComponentAccessError = SystemComponentAccessError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAccessError, SystemComponentAccessError)
        assert createdSystemComponentAccessError == self.systemComponentAccessError
        assert createdSystemComponentAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAccessError = SystemComponentAccessError.__init_from_json__(self.systemComponentAccessError.to_json())
        assert isinstance(createdSystemComponentAccessError, SystemComponentAccessError)
        assert createdSystemComponentAccessError == self.systemComponentAccessError

        with self.assertRaises(TypeError):
            SystemComponentAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAccessError = SystemComponentAccessError.__init_from_bytes__(self.systemComponentAccessError.to_bytes())
        assert isinstance(createdSystemComponentAccessError, SystemComponentAccessError)
        assert createdSystemComponentAccessError == self.systemComponentAccessError

        with self.assertRaises(TypeError):
            SystemComponentAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentAccessError, attributeName, newValue)
            assert getattr(self.systemComponentAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAccessError, attributeName, badValue)
            assert getattr(self.systemComponentAccessError, attributeName) == newValue

            self.systemComponentAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAccessError, attributeName, newValue)
            self.systemComponentAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAccessError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentAccessError, attributeName)
            setattr(self.systemComponentAccessError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAccessError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAccessError.check_attributes_conformity() == False
            assert self.systemComponentAccessError.isConform == False
            assert str(self.systemComponentAccessError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAccessError, f"_{attributeName}", value)
            assert getattr(self.systemComponentAccessError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAccessError.set_target_from_instance(source) == True
        assert self.systemComponentAccessError.targetId == 55
        assert self.systemComponentAccessError.targetClassUuid == source.uuid
        assert self.systemComponentAccessError.targetClassName == source.className
        assert self.systemComponentAccessError.targetClassId == 12
        assert self.systemComponentAccessError.targetClassCode == 0x120
        assert self.systemComponentAccessError.targetComponentName == source.componentName
        assert self.systemComponentAccessError.targetComponentType == source.componentType
        assert self.systemComponentAccessError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessError.set_target_from_instance(badSource) == False
        assert self.systemComponentAccessError.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessError.set_target_from_instance(source) == False

        self.systemComponentAccessError.lock()
        assert self.systemComponentAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentAccessError.set_target_from_component(source) == True
        assert self.systemComponentAccessError.targetId == 55
        assert self.systemComponentAccessError.targetClassUuid == source.uuid
        assert self.systemComponentAccessError.targetClassName == source.className
        assert self.systemComponentAccessError.targetClassId == 12
        assert self.systemComponentAccessError.targetClassCode == 0x120
        assert self.systemComponentAccessError.targetComponentName == source.componentName
        assert self.systemComponentAccessError.targetComponentType == source.componentType
        assert self.systemComponentAccessError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessError.set_target_from_component(badSource) == False
        assert self.systemComponentAccessError.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessError.set_target_from_component(source) == False

        self.systemComponentAccessError.lock()
        assert self.systemComponentAccessError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAccessError.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.systemComponentAccessError.accessorName == "new user"
        assert self.systemComponentAccessError.accessType == "write"
        assert self.systemComponentAccessError.targetComponentName == "new component"
        assert self.systemComponentAccessError.targetComponentType == "soundCard"
        assert self.systemComponentAccessError.targetSystemId == 8
        assert self.systemComponentAccessError.targetId == 43
        assert self.systemComponentAccessError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAccessError.targetClassName == "NewTarget"
        assert self.systemComponentAccessError.targetClassId == 11
        assert self.systemComponentAccessError.targetClassCode == 257
        assert self.systemComponentAccessError.description == "updated"

        assert self.systemComponentAccessError.update({"unknownKey": 1}) == False
        assert self.systemComponentAccessError.update("not_a_dict") == False
        assert self.systemComponentAccessError.update({"readOnly": True}) == True
        assert self.systemComponentAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAccessError.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentAccessError.checksum
        assert "checksum" not in self.systemComponentAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAccessError(readOnly=False)
        assert target.from_dict(self.systemComponentAccessError.to_dict()) == True
        assert target == self.systemComponentAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAccessError)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.systemComponentAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAccessError.uuid == "restored-uuid"
        assert self.systemComponentAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAccessError.checksum
        assert self.systemComponentAccessError.restore_identity({}) == False
        assert self.systemComponentAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAccessError.clone()
            assert clone.uuid != self.systemComponentAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAccessError = self.build_systemComponentAccessError(readOnly=True)
        assert lockedSystemComponentAccessError.unlock() == True
        assert lockedSystemComponentAccessError.instanceVersion == 2
        assert lockedSystemComponentAccessError.unlock() == False
        assert lockedSystemComponentAccessError.instanceVersion == 2
