"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemChecksumVerified import *

class Test_systemChecksumVerified_u(unittest.TestCase):
    """
        testing class of the SystemChecksumVerified

            attribute:
                systemChecksumVerified: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemChecksumVerified(self, readOnly: bool = False):
        return SystemChecksumVerified(
            id=1,
            isValid=False,
            accessorName="test user",
            accessType="read",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemChecksumVerified",
            event="system checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemChecksumVerified",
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
            self.systemChecksumVerified = self.build_systemChecksumVerified()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemChecksumVerified, SystemChecksumVerified)
        assert isinstance(self.systemChecksumVerified, SystemAccessEvent)
        assert isinstance(self.systemChecksumVerified, SystemEvent)
        assert isinstance(self.systemChecksumVerified, ClassAccessEvent)
        assert isinstance(self.systemChecksumVerified, ClassEvent)
        assert isinstance(self.systemChecksumVerified, Event)
        assert isinstance(self.systemChecksumVerified, MainClass)
        assert isinstance(self.systemChecksumVerified, Exception)

        assert self.systemChecksumVerified.id == 1
        assert self.systemChecksumVerified.isValid == False
        assert self.systemChecksumVerified.accessorName == "test user"
        assert self.systemChecksumVerified.accessType == "read"
        assert self.systemChecksumVerified.targetSystemName == "office-computer"
        assert self.systemChecksumVerified.targetSystemMachine == "AMD64"
        assert self.systemChecksumVerified.targetSystemComponentCount == 4
        assert self.systemChecksumVerified.targetId == 42
        assert self.systemChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.systemChecksumVerified.targetClassName == "TestTarget"
        assert self.systemChecksumVerified.targetClassId == 10
        assert self.systemChecksumVerified.targetClassCode == 256
        assert self.systemChecksumVerified.eventType == "systemChecksumVerified"
        assert self.systemChecksumVerified.event == "system checksum verified"
        assert self.systemChecksumVerified.classType == "SystemChecksumVerified"
        assert self.systemChecksumVerified.className == "SystemChecksumVerified"
        assert self.systemChecksumVerified.isConform == True

    def test_creation(self):
        defaultSystemChecksumVerified = SystemChecksumVerified()
        assert defaultSystemChecksumVerified.id == 0
        assert defaultSystemChecksumVerified.readOnly == True
        assert defaultSystemChecksumVerified.isValid == True
        assert defaultSystemChecksumVerified.accessorName == ""
        assert defaultSystemChecksumVerified.accessType == "verify"
        assert defaultSystemChecksumVerified.targetSystemName == ""
        assert defaultSystemChecksumVerified.targetSystemMachine == ""
        assert defaultSystemChecksumVerified.targetSystemComponentCount == 0
        assert defaultSystemChecksumVerified.targetId == 0
        assert defaultSystemChecksumVerified.targetClassUuid == ""
        assert defaultSystemChecksumVerified.targetClassName == ""
        assert defaultSystemChecksumVerified.targetClassId == 0
        assert defaultSystemChecksumVerified.targetClassCode == 0
        assert defaultSystemChecksumVerified.eventType == "systemAccessEvent"
        assert defaultSystemChecksumVerified.event == "system checksum verified"
        assert defaultSystemChecksumVerified.eventCode == 0
        assert defaultSystemChecksumVerified.eventLevel == 0
        assert defaultSystemChecksumVerified.classType == "SystemChecksumVerified"
        assert defaultSystemChecksumVerified.className == "SystemChecksumVerified"
        assert defaultSystemChecksumVerified.isConform == True

        with self.assertRaises(SystemChecksumVerified):
            raise defaultSystemChecksumVerified
        with self.assertRaises(SystemAccessEvent):
            raise defaultSystemChecksumVerified
        with self.assertRaises(SystemEvent):
            raise defaultSystemChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultSystemChecksumVerified
        with self.assertRaises(Event):
            raise defaultSystemChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
            ("accessorName", 123),
            ("accessType", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemChecksumVerified.to_dict()
        createdSystemChecksumVerified = SystemChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdSystemChecksumVerified, SystemChecksumVerified)
        assert createdSystemChecksumVerified == self.systemChecksumVerified
        assert createdSystemChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemChecksumVerified = SystemChecksumVerified.__init_from_json__(self.systemChecksumVerified.to_json())
        assert isinstance(createdSystemChecksumVerified, SystemChecksumVerified)
        assert createdSystemChecksumVerified == self.systemChecksumVerified

        with self.assertRaises(TypeError):
            SystemChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemChecksumVerified = SystemChecksumVerified.__init_from_bytes__(self.systemChecksumVerified.to_bytes())
        assert isinstance(createdSystemChecksumVerified, SystemChecksumVerified)
        assert createdSystemChecksumVerified == self.systemChecksumVerified

        with self.assertRaises(TypeError):
            SystemChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemChecksumVerified, attributeName, newValue)
            assert getattr(self.systemChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemChecksumVerified, attributeName, badValue)
            assert getattr(self.systemChecksumVerified, attributeName) == newValue

            self.systemChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemChecksumVerified, attributeName, newValue)
            self.systemChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
            ("accessorName", 123),
            ("accessType", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemChecksumVerified, attributeName)
            setattr(self.systemChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.systemChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.systemChecksumVerified.check_attributes_conformity() == False
            assert self.systemChecksumVerified.isConform == False
            assert str(self.systemChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.systemChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.systemChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.systemChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemChecksumVerified.set_target_from_instance(source) == True
        assert self.systemChecksumVerified.targetId == 55
        assert self.systemChecksumVerified.targetClassUuid == source.uuid
        assert self.systemChecksumVerified.targetClassName == source.className
        assert self.systemChecksumVerified.targetClassId == 12
        assert self.systemChecksumVerified.targetClassCode == 0x120
        assert self.systemChecksumVerified.targetSystemName == source.systemName
        assert self.systemChecksumVerified.targetSystemMachine == source.systemMachine
        assert self.systemChecksumVerified.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemChecksumVerified.set_target_from_instance(badSource) == False
        assert self.systemChecksumVerified.targetId == 55

        source._systemName = 123
        assert self.systemChecksumVerified.set_target_from_instance(source) == False

        self.systemChecksumVerified.lock()
        assert self.systemChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemChecksumVerified.set_target_from_system(source) == True
        assert self.systemChecksumVerified.targetId == 55
        assert self.systemChecksumVerified.targetClassUuid == source.uuid
        assert self.systemChecksumVerified.targetClassName == source.className
        assert self.systemChecksumVerified.targetClassId == 12
        assert self.systemChecksumVerified.targetClassCode == 0x120
        assert self.systemChecksumVerified.targetSystemName == source.systemName
        assert self.systemChecksumVerified.targetSystemMachine == source.systemMachine
        assert self.systemChecksumVerified.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemChecksumVerified.set_target_from_system(badSource) == False
        assert self.systemChecksumVerified.targetId == 55

        source._systemName = 123
        assert self.systemChecksumVerified.set_target_from_system(source) == False

        self.systemChecksumVerified.lock()
        assert self.systemChecksumVerified.set_target_from_system(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.systemChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.systemChecksumVerified.isValid == True
        assert self.systemChecksumVerified.targetId == 55
        assert self.systemChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.systemChecksumVerified.isValid == False
        assert self.systemChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.systemChecksumVerified.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._systemName = 123
        assert self.systemChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.systemChecksumVerified.lock()
        assert self.systemChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.systemChecksumVerified.update({
            "isValid": True,
            "accessorName": "new user",
            "accessType": "write",
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemChecksumVerified.isValid == True
        assert self.systemChecksumVerified.accessorName == "new user"
        assert self.systemChecksumVerified.accessType == "write"
        assert self.systemChecksumVerified.targetSystemName == "new-computer"
        assert self.systemChecksumVerified.targetSystemMachine == "arm64"
        assert self.systemChecksumVerified.targetSystemComponentCount == 5
        assert self.systemChecksumVerified.targetId == 43
        assert self.systemChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.systemChecksumVerified.targetClassName == "NewTarget"
        assert self.systemChecksumVerified.targetClassId == 11
        assert self.systemChecksumVerified.targetClassCode == 257
        assert self.systemChecksumVerified.description == "updated"

        assert self.systemChecksumVerified.update({"unknownKey": 1}) == False
        assert self.systemChecksumVerified.update("not_a_dict") == False
        assert self.systemChecksumVerified.update({"readOnly": True}) == True
        assert self.systemChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemChecksumVerified.to_dict()
        assert data["isValid"] == False
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemChecksumVerified.checksum
        assert "checksum" not in self.systemChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemChecksumVerified(readOnly=False)
        assert target.from_dict(self.systemChecksumVerified.to_dict()) == True
        assert target == self.systemChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemChecksumVerified)
        assert "isValid: False" in text
        assert "accessorName: test user" in text
        assert "accessType: read" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemChecksumVerified.uuid == "restored-uuid"
        assert self.systemChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemChecksumVerified.checksum
        assert self.systemChecksumVerified.restore_identity({}) == False
        assert self.systemChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemChecksumVerified.clone()
            assert clone.uuid != self.systemChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemChecksumVerified = self.build_systemChecksumVerified(readOnly=True)
        assert lockedSystemChecksumVerified.unlock() == True
        assert lockedSystemChecksumVerified.instanceVersion == 2
        assert lockedSystemChecksumVerified.unlock() == False
        assert lockedSystemChecksumVerified.instanceVersion == 2
