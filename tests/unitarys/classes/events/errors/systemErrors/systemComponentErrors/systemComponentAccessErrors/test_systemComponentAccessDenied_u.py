"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessDenied import *

class Test_systemComponentAccessDenied_u(unittest.TestCase):
    """
        testing class of the SystemComponentAccessDenied

            attribute:
                systemComponentAccessDenied: class to test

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

    def build_systemComponentAccessDenied(self, readOnly: bool = False):
        return SystemComponentAccessDenied(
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
            eventType="systemComponentAccessDenied",
            event="system component access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAccessDenied",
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
            self.systemComponentAccessDenied = self.build_systemComponentAccessDenied()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAccessDenied, SystemComponentAccessDenied)
        assert isinstance(self.systemComponentAccessDenied, SystemComponentAccessError)
        assert isinstance(self.systemComponentAccessDenied, SystemComponentError)
        assert isinstance(self.systemComponentAccessDenied, SystemComponentEvent)
        assert isinstance(self.systemComponentAccessDenied, ClassAccessError)
        assert isinstance(self.systemComponentAccessDenied, ClassAccessEvent)
        assert isinstance(self.systemComponentAccessDenied, ClassError)
        assert isinstance(self.systemComponentAccessDenied, ClassEvent)
        assert isinstance(self.systemComponentAccessDenied, Error)
        assert isinstance(self.systemComponentAccessDenied, Event)
        assert isinstance(self.systemComponentAccessDenied, MainClass)
        assert isinstance(self.systemComponentAccessDenied, Exception)

        assert self.systemComponentAccessDenied.id == 1
        assert self.systemComponentAccessDenied.accessorName == "test user"
        assert self.systemComponentAccessDenied.accessType == "read"
        assert self.systemComponentAccessDenied.targetComponentName == "test component"
        assert self.systemComponentAccessDenied.targetComponentType == "graphicCard"
        assert self.systemComponentAccessDenied.targetSystemId == 7
        assert self.systemComponentAccessDenied.targetId == 42
        assert self.systemComponentAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAccessDenied.targetClassName == "TestTarget"
        assert self.systemComponentAccessDenied.targetClassId == 10
        assert self.systemComponentAccessDenied.targetClassCode == 256
        assert self.systemComponentAccessDenied.eventType == "systemComponentAccessDenied"
        assert self.systemComponentAccessDenied.event == "system component access denied"
        assert self.systemComponentAccessDenied.classType == "SystemComponentAccessDenied"
        assert self.systemComponentAccessDenied.className == "SystemComponentAccessDenied"
        assert self.systemComponentAccessDenied.isConform == True

    def test_creation(self):
        defaultSystemComponentAccessDenied = SystemComponentAccessDenied()
        assert defaultSystemComponentAccessDenied.id == 0
        assert defaultSystemComponentAccessDenied.readOnly == True
        assert defaultSystemComponentAccessDenied.accessorName == ""
        assert defaultSystemComponentAccessDenied.accessType == "read"
        assert defaultSystemComponentAccessDenied.targetComponentName == ""
        assert defaultSystemComponentAccessDenied.targetComponentType == ""
        assert defaultSystemComponentAccessDenied.targetSystemId == 0
        assert defaultSystemComponentAccessDenied.targetId == 0
        assert defaultSystemComponentAccessDenied.targetClassUuid == ""
        assert defaultSystemComponentAccessDenied.targetClassName == ""
        assert defaultSystemComponentAccessDenied.targetClassId == 0
        assert defaultSystemComponentAccessDenied.targetClassCode == 0
        assert defaultSystemComponentAccessDenied.eventType == "systemComponentAccessError"
        assert defaultSystemComponentAccessDenied.event == "system component access denied"
        assert defaultSystemComponentAccessDenied.eventCode == 403
        assert defaultSystemComponentAccessDenied.eventLevel == 3
        assert defaultSystemComponentAccessDenied.classType == "SystemComponentAccessDenied"
        assert defaultSystemComponentAccessDenied.className == "SystemComponentAccessDenied"
        assert defaultSystemComponentAccessDenied.isConform == True

        with self.assertRaises(SystemComponentAccessDenied):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(ClassError):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(Error):
            raise defaultSystemComponentAccessDenied
        with self.assertRaises(Event):
            raise defaultSystemComponentAccessDenied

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
                SystemComponentAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAccessDenied.to_dict()
        createdSystemComponentAccessDenied = SystemComponentAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAccessDenied, SystemComponentAccessDenied)
        assert createdSystemComponentAccessDenied == self.systemComponentAccessDenied
        assert createdSystemComponentAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAccessDenied = SystemComponentAccessDenied.__init_from_json__(self.systemComponentAccessDenied.to_json())
        assert isinstance(createdSystemComponentAccessDenied, SystemComponentAccessDenied)
        assert createdSystemComponentAccessDenied == self.systemComponentAccessDenied

        with self.assertRaises(TypeError):
            SystemComponentAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAccessDenied = SystemComponentAccessDenied.__init_from_bytes__(self.systemComponentAccessDenied.to_bytes())
        assert isinstance(createdSystemComponentAccessDenied, SystemComponentAccessDenied)
        assert createdSystemComponentAccessDenied == self.systemComponentAccessDenied

        with self.assertRaises(TypeError):
            SystemComponentAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentAccessDenied, attributeName, newValue)
            assert getattr(self.systemComponentAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAccessDenied, attributeName, badValue)
            assert getattr(self.systemComponentAccessDenied, attributeName) == newValue

            self.systemComponentAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAccessDenied, attributeName, newValue)
            self.systemComponentAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAccessDenied.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentAccessDenied, attributeName)
            setattr(self.systemComponentAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAccessDenied.check_attributes_conformity() == False
            assert self.systemComponentAccessDenied.isConform == False
            assert str(self.systemComponentAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAccessDenied, f"_{attributeName}", value)
            assert getattr(self.systemComponentAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAccessDenied.set_target_from_instance(source) == True
        assert self.systemComponentAccessDenied.targetId == 55
        assert self.systemComponentAccessDenied.targetClassUuid == source.uuid
        assert self.systemComponentAccessDenied.targetClassName == source.className
        assert self.systemComponentAccessDenied.targetClassId == 12
        assert self.systemComponentAccessDenied.targetClassCode == 0x120
        assert self.systemComponentAccessDenied.targetComponentName == source.componentName
        assert self.systemComponentAccessDenied.targetComponentType == source.componentType
        assert self.systemComponentAccessDenied.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessDenied.set_target_from_instance(badSource) == False
        assert self.systemComponentAccessDenied.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessDenied.set_target_from_instance(source) == False

        self.systemComponentAccessDenied.lock()
        assert self.systemComponentAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentAccessDenied.set_target_from_component(source) == True
        assert self.systemComponentAccessDenied.targetId == 55
        assert self.systemComponentAccessDenied.targetClassUuid == source.uuid
        assert self.systemComponentAccessDenied.targetClassName == source.className
        assert self.systemComponentAccessDenied.targetClassId == 12
        assert self.systemComponentAccessDenied.targetClassCode == 0x120
        assert self.systemComponentAccessDenied.targetComponentName == source.componentName
        assert self.systemComponentAccessDenied.targetComponentType == source.componentType
        assert self.systemComponentAccessDenied.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentAccessDenied.set_target_from_component(badSource) == False
        assert self.systemComponentAccessDenied.targetId == 55

        source._componentName = 123
        assert self.systemComponentAccessDenied.set_target_from_component(source) == False

        self.systemComponentAccessDenied.lock()
        assert self.systemComponentAccessDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAccessDenied.update({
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
        assert self.systemComponentAccessDenied.accessorName == "new user"
        assert self.systemComponentAccessDenied.accessType == "write"
        assert self.systemComponentAccessDenied.targetComponentName == "new component"
        assert self.systemComponentAccessDenied.targetComponentType == "soundCard"
        assert self.systemComponentAccessDenied.targetSystemId == 8
        assert self.systemComponentAccessDenied.targetId == 43
        assert self.systemComponentAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAccessDenied.targetClassName == "NewTarget"
        assert self.systemComponentAccessDenied.targetClassId == 11
        assert self.systemComponentAccessDenied.targetClassCode == 257
        assert self.systemComponentAccessDenied.description == "updated"

        assert self.systemComponentAccessDenied.update({"unknownKey": 1}) == False
        assert self.systemComponentAccessDenied.update("not_a_dict") == False
        assert self.systemComponentAccessDenied.update({"readOnly": True}) == True
        assert self.systemComponentAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAccessDenied.to_dict()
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
        assert data["checksum"] == self.systemComponentAccessDenied.checksum
        assert "checksum" not in self.systemComponentAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAccessDenied(readOnly=False)
        assert target.from_dict(self.systemComponentAccessDenied.to_dict()) == True
        assert target == self.systemComponentAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAccessDenied)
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
        assert self.systemComponentAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAccessDenied.uuid == "restored-uuid"
        assert self.systemComponentAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAccessDenied.checksum
        assert self.systemComponentAccessDenied.restore_identity({}) == False
        assert self.systemComponentAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAccessDenied.clone()
            assert clone.uuid != self.systemComponentAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAccessDenied = self.build_systemComponentAccessDenied(readOnly=True)
        assert lockedSystemComponentAccessDenied.unlock() == True
        assert lockedSystemComponentAccessDenied.instanceVersion == 2
        assert lockedSystemComponentAccessDenied.unlock() == False
        assert lockedSystemComponentAccessDenied.instanceVersion == 2
