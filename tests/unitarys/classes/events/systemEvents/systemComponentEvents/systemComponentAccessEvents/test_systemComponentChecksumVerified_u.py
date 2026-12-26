"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *

class Test_systemComponentChecksumVerified_u(unittest.TestCase):
    """
        testing class of the SystemComponentChecksumVerified

            attribute:
                systemComponentChecksumVerified: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemComponentChecksumVerified(self, readOnly: bool = False):
        return SystemComponentChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="systemComponentChecksumVerified",
            event="system component checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentChecksumVerified",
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
            self.systemComponentChecksumVerified = self.build_systemComponentChecksumVerified()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentChecksumVerified, SystemComponentChecksumVerified)
        assert isinstance(self.systemComponentChecksumVerified, SystemComponentAccessEvent)
        assert isinstance(self.systemComponentChecksumVerified, SystemComponentEvent)
        assert isinstance(self.systemComponentChecksumVerified, ClassAccessEvent)
        assert isinstance(self.systemComponentChecksumVerified, ClassEvent)
        assert isinstance(self.systemComponentChecksumVerified, Event)
        assert isinstance(self.systemComponentChecksumVerified, MainClass)
        assert isinstance(self.systemComponentChecksumVerified, Exception)

        assert self.systemComponentChecksumVerified.id == 1
        assert self.systemComponentChecksumVerified.isValid == False
        assert self.systemComponentChecksumVerified.accessorName == "test user"
        assert self.systemComponentChecksumVerified.accessType == "read"
        assert self.systemComponentChecksumVerified.targetComponentName == "test component"
        assert self.systemComponentChecksumVerified.targetComponentType == "graphicCard"
        assert self.systemComponentChecksumVerified.targetSystemId == 7
        assert self.systemComponentChecksumVerified.targetId == 42
        assert self.systemComponentChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentChecksumVerified.targetClassName == "TestTarget"
        assert self.systemComponentChecksumVerified.targetClassId == 10
        assert self.systemComponentChecksumVerified.targetClassCode == 256
        assert self.systemComponentChecksumVerified.eventType == "systemComponentChecksumVerified"
        assert self.systemComponentChecksumVerified.event == "system component checksum verified"
        assert self.systemComponentChecksumVerified.classType == "SystemComponentChecksumVerified"
        assert self.systemComponentChecksumVerified.className == "SystemComponentChecksumVerified"
        assert self.systemComponentChecksumVerified.isConform == True

    def test_creation(self):
        defaultSystemComponentChecksumVerified = SystemComponentChecksumVerified()
        assert defaultSystemComponentChecksumVerified.id == 0
        assert defaultSystemComponentChecksumVerified.readOnly == True
        assert defaultSystemComponentChecksumVerified.isValid == True
        assert defaultSystemComponentChecksumVerified.accessorName == ""
        assert defaultSystemComponentChecksumVerified.accessType == "verify"
        assert defaultSystemComponentChecksumVerified.targetComponentName == ""
        assert defaultSystemComponentChecksumVerified.targetComponentType == ""
        assert defaultSystemComponentChecksumVerified.targetSystemId == 0
        assert defaultSystemComponentChecksumVerified.targetId == 0
        assert defaultSystemComponentChecksumVerified.targetClassUuid == ""
        assert defaultSystemComponentChecksumVerified.targetClassName == ""
        assert defaultSystemComponentChecksumVerified.targetClassId == 0
        assert defaultSystemComponentChecksumVerified.targetClassCode == 0
        assert defaultSystemComponentChecksumVerified.eventType == "systemComponentAccessEvent"
        assert defaultSystemComponentChecksumVerified.event == "system component checksum verified"
        assert defaultSystemComponentChecksumVerified.eventCode == 0
        assert defaultSystemComponentChecksumVerified.eventLevel == 0
        assert defaultSystemComponentChecksumVerified.classType == "SystemComponentChecksumVerified"
        assert defaultSystemComponentChecksumVerified.className == "SystemComponentChecksumVerified"
        assert defaultSystemComponentChecksumVerified.isConform == True

        with self.assertRaises(SystemComponentChecksumVerified):
            raise defaultSystemComponentChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultSystemComponentChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemComponentChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentChecksumVerified
        with self.assertRaises(Event):
            raise defaultSystemComponentChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
                SystemComponentChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentChecksumVerified.to_dict()
        createdSystemComponentChecksumVerified = SystemComponentChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentChecksumVerified, SystemComponentChecksumVerified)
        assert createdSystemComponentChecksumVerified == self.systemComponentChecksumVerified
        assert createdSystemComponentChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentChecksumVerified = SystemComponentChecksumVerified.__init_from_json__(self.systemComponentChecksumVerified.to_json())
        assert isinstance(createdSystemComponentChecksumVerified, SystemComponentChecksumVerified)
        assert createdSystemComponentChecksumVerified == self.systemComponentChecksumVerified

        with self.assertRaises(TypeError):
            SystemComponentChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentChecksumVerified = SystemComponentChecksumVerified.__init_from_bytes__(self.systemComponentChecksumVerified.to_bytes())
        assert isinstance(createdSystemComponentChecksumVerified, SystemComponentChecksumVerified)
        assert createdSystemComponentChecksumVerified == self.systemComponentChecksumVerified

        with self.assertRaises(TypeError):
            SystemComponentChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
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
            setattr(self.systemComponentChecksumVerified, attributeName, newValue)
            assert getattr(self.systemComponentChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentChecksumVerified, attributeName, badValue)
            assert getattr(self.systemComponentChecksumVerified, attributeName) == newValue

            self.systemComponentChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentChecksumVerified, attributeName, newValue)
            self.systemComponentChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
            value = getattr(self.systemComponentChecksumVerified, attributeName)
            setattr(self.systemComponentChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentChecksumVerified.check_attributes_conformity() == False
            assert self.systemComponentChecksumVerified.isConform == False
            assert str(self.systemComponentChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.systemComponentChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.systemComponentChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentChecksumVerified.set_target_from_instance(source) == True
        assert self.systemComponentChecksumVerified.targetId == 55
        assert self.systemComponentChecksumVerified.targetClassUuid == source.uuid
        assert self.systemComponentChecksumVerified.targetClassName == source.className
        assert self.systemComponentChecksumVerified.targetClassId == 12
        assert self.systemComponentChecksumVerified.targetClassCode == 0x120
        assert self.systemComponentChecksumVerified.targetComponentName == source.componentName
        assert self.systemComponentChecksumVerified.targetComponentType == source.componentType
        assert self.systemComponentChecksumVerified.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentChecksumVerified.set_target_from_instance(badSource) == False
        assert self.systemComponentChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.systemComponentChecksumVerified.set_target_from_instance(source) == False

        self.systemComponentChecksumVerified.lock()
        assert self.systemComponentChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentChecksumVerified.set_target_from_component(source) == True
        assert self.systemComponentChecksumVerified.targetId == 55
        assert self.systemComponentChecksumVerified.targetClassUuid == source.uuid
        assert self.systemComponentChecksumVerified.targetClassName == source.className
        assert self.systemComponentChecksumVerified.targetClassId == 12
        assert self.systemComponentChecksumVerified.targetClassCode == 0x120
        assert self.systemComponentChecksumVerified.targetComponentName == source.componentName
        assert self.systemComponentChecksumVerified.targetComponentType == source.componentType
        assert self.systemComponentChecksumVerified.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentChecksumVerified.set_target_from_component(badSource) == False
        assert self.systemComponentChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.systemComponentChecksumVerified.set_target_from_component(source) == False

        self.systemComponentChecksumVerified.lock()
        assert self.systemComponentChecksumVerified.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.systemComponentChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.systemComponentChecksumVerified.isValid == True
        assert self.systemComponentChecksumVerified.targetId == 55
        assert self.systemComponentChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.systemComponentChecksumVerified.isValid == False
        assert self.systemComponentChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.systemComponentChecksumVerified.verify_instance_checksum(MainClass(), "bad checksum") == False

        source._componentName = 123
        assert self.systemComponentChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.systemComponentChecksumVerified.lock()
        assert self.systemComponentChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentChecksumVerified.update({
            "isValid": True,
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
        assert self.systemComponentChecksumVerified.isValid == True
        assert self.systemComponentChecksumVerified.accessorName == "new user"
        assert self.systemComponentChecksumVerified.accessType == "write"
        assert self.systemComponentChecksumVerified.targetComponentName == "new component"
        assert self.systemComponentChecksumVerified.targetComponentType == "soundCard"
        assert self.systemComponentChecksumVerified.targetSystemId == 8
        assert self.systemComponentChecksumVerified.targetId == 43
        assert self.systemComponentChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.systemComponentChecksumVerified.targetClassName == "NewTarget"
        assert self.systemComponentChecksumVerified.targetClassId == 11
        assert self.systemComponentChecksumVerified.targetClassCode == 257
        assert self.systemComponentChecksumVerified.description == "updated"

        assert self.systemComponentChecksumVerified.update({"unknownKey": 1}) == False
        assert self.systemComponentChecksumVerified.update("not_a_dict") == False
        assert self.systemComponentChecksumVerified.update({"readOnly": True}) == True
        assert self.systemComponentChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentChecksumVerified.to_dict()
        assert data["isValid"] == False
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
        assert data["checksum"] == self.systemComponentChecksumVerified.checksum
        assert "checksum" not in self.systemComponentChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentChecksumVerified(readOnly=False)
        assert target.from_dict(self.systemComponentChecksumVerified.to_dict()) == True
        assert target == self.systemComponentChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentChecksumVerified)
        assert "isValid: False" in text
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
        assert self.systemComponentChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentChecksumVerified.uuid == "restored-uuid"
        assert self.systemComponentChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentChecksumVerified.checksum
        assert self.systemComponentChecksumVerified.restore_identity({}) == False
        assert self.systemComponentChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentChecksumVerified.clone()
            assert clone.uuid != self.systemComponentChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentChecksumVerified = self.build_systemComponentChecksumVerified(readOnly=True)
        assert lockedSystemComponentChecksumVerified.unlock() == True
        assert lockedSystemComponentChecksumVerified.instanceVersion == 2
        assert lockedSystemComponentChecksumVerified.unlock() == False
        assert lockedSystemComponentChecksumVerified.instanceVersion == 2
