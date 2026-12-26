"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessError import *

class Test_systemAccessError_u(unittest.TestCase):
    """
        testing class of the SystemAccessError

            attribute:
                systemAccessError: class to test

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
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemAccessError(self, readOnly: bool = False):
        return SystemAccessError(
            id=1,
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
            eventType="systemAccessError",
            event="system access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAccessError",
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
            self.systemAccessError = self.build_systemAccessError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemAccessError, SystemAccessError)
        assert isinstance(self.systemAccessError, SystemError)
        assert isinstance(self.systemAccessError, SystemEvent)
        assert isinstance(self.systemAccessError, ClassAccessError)
        assert isinstance(self.systemAccessError, ClassAccessEvent)
        assert isinstance(self.systemAccessError, ClassError)
        assert isinstance(self.systemAccessError, ClassEvent)
        assert isinstance(self.systemAccessError, Error)
        assert isinstance(self.systemAccessError, Event)
        assert isinstance(self.systemAccessError, MainClass)
        assert isinstance(self.systemAccessError, Exception)

        assert self.systemAccessError.id == 1
        assert self.systemAccessError.accessorName == "test user"
        assert self.systemAccessError.accessType == "read"
        assert self.systemAccessError.targetSystemName == "office-computer"
        assert self.systemAccessError.targetSystemMachine == "AMD64"
        assert self.systemAccessError.targetSystemComponentCount == 4
        assert self.systemAccessError.targetId == 42
        assert self.systemAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemAccessError.targetClassName == "TestTarget"
        assert self.systemAccessError.targetClassId == 10
        assert self.systemAccessError.targetClassCode == 256
        assert self.systemAccessError.eventType == "systemAccessError"
        assert self.systemAccessError.event == "system access error"
        assert self.systemAccessError.classType == "SystemAccessError"
        assert self.systemAccessError.className == "SystemAccessError"
        assert self.systemAccessError.isConform == True

    def test_creation(self):
        defaultSystemAccessError = SystemAccessError()
        assert defaultSystemAccessError.id == 0
        assert defaultSystemAccessError.readOnly == True
        assert defaultSystemAccessError.accessorName == ""
        assert defaultSystemAccessError.accessType == "read"
        assert defaultSystemAccessError.targetSystemName == ""
        assert defaultSystemAccessError.targetSystemMachine == ""
        assert defaultSystemAccessError.targetSystemComponentCount == 0
        assert defaultSystemAccessError.targetId == 0
        assert defaultSystemAccessError.targetClassUuid == ""
        assert defaultSystemAccessError.targetClassName == ""
        assert defaultSystemAccessError.targetClassId == 0
        assert defaultSystemAccessError.targetClassCode == 0
        assert defaultSystemAccessError.eventType == "systemAccessError"
        assert defaultSystemAccessError.event == "system access error"
        assert defaultSystemAccessError.eventCode == 403
        assert defaultSystemAccessError.eventLevel == 2
        assert defaultSystemAccessError.classType == "SystemAccessError"
        assert defaultSystemAccessError.className == "SystemAccessError"
        assert defaultSystemAccessError.isConform == True

        with self.assertRaises(SystemAccessError):
            raise defaultSystemAccessError
        with self.assertRaises(SystemError):
            raise defaultSystemAccessError
        with self.assertRaises(SystemEvent):
            raise defaultSystemAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultSystemAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemAccessError
        with self.assertRaises(ClassError):
            raise defaultSystemAccessError
        with self.assertRaises(ClassEvent):
            raise defaultSystemAccessError
        with self.assertRaises(Error):
            raise defaultSystemAccessError
        with self.assertRaises(Event):
            raise defaultSystemAccessError

        for attributeName, badValue in [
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
                SystemAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemAccessError.to_dict()
        createdSystemAccessError = SystemAccessError.__init_from_dict__(validDict)
        assert isinstance(createdSystemAccessError, SystemAccessError)
        assert createdSystemAccessError == self.systemAccessError
        assert createdSystemAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemAccessError = SystemAccessError.__init_from_json__(self.systemAccessError.to_json())
        assert isinstance(createdSystemAccessError, SystemAccessError)
        assert createdSystemAccessError == self.systemAccessError

        with self.assertRaises(TypeError):
            SystemAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemAccessError = SystemAccessError.__init_from_bytes__(self.systemAccessError.to_bytes())
        assert isinstance(createdSystemAccessError, SystemAccessError)
        assert createdSystemAccessError == self.systemAccessError

        with self.assertRaises(TypeError):
            SystemAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.systemAccessError, attributeName, newValue)
            assert getattr(self.systemAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemAccessError, attributeName, badValue)
            assert getattr(self.systemAccessError, attributeName) == newValue

            self.systemAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemAccessError, attributeName, newValue)
            self.systemAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemAccessError.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.systemAccessError, attributeName)
            setattr(self.systemAccessError, f"_{attributeName}", badValue)
            assert getattr(self.systemAccessError, f"check_{attributeName}_conformity")() == False
            assert self.systemAccessError.check_attributes_conformity() == False
            assert self.systemAccessError.isConform == False
            assert str(self.systemAccessError) == NOT_CONFORM_TEXT

            setattr(self.systemAccessError, f"_{attributeName}", value)
            assert getattr(self.systemAccessError, f"check_{attributeName}_conformity")() == True
            assert self.systemAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemAccessError.set_target_from_instance(source) == True
        assert self.systemAccessError.targetId == 55
        assert self.systemAccessError.targetClassUuid == source.uuid
        assert self.systemAccessError.targetClassName == source.className
        assert self.systemAccessError.targetClassId == 12
        assert self.systemAccessError.targetClassCode == 0x120
        assert self.systemAccessError.targetSystemName == source.systemName
        assert self.systemAccessError.targetSystemMachine == source.systemMachine
        assert self.systemAccessError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessError.set_target_from_instance(badSource) == False
        assert self.systemAccessError.targetId == 55

        source._systemName = 123
        assert self.systemAccessError.set_target_from_instance(source) == False

        self.systemAccessError.lock()
        assert self.systemAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemAccessError.set_target_from_system(source) == True
        assert self.systemAccessError.targetId == 55
        assert self.systemAccessError.targetClassUuid == source.uuid
        assert self.systemAccessError.targetClassName == source.className
        assert self.systemAccessError.targetClassId == 12
        assert self.systemAccessError.targetClassCode == 0x120
        assert self.systemAccessError.targetSystemName == source.systemName
        assert self.systemAccessError.targetSystemMachine == source.systemMachine
        assert self.systemAccessError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessError.set_target_from_system(badSource) == False
        assert self.systemAccessError.targetId == 55

        source._systemName = 123
        assert self.systemAccessError.set_target_from_system(source) == False

        self.systemAccessError.lock()
        assert self.systemAccessError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemAccessError.update({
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
        assert self.systemAccessError.accessorName == "new user"
        assert self.systemAccessError.accessType == "write"
        assert self.systemAccessError.targetSystemName == "new-computer"
        assert self.systemAccessError.targetSystemMachine == "arm64"
        assert self.systemAccessError.targetSystemComponentCount == 5
        assert self.systemAccessError.targetId == 43
        assert self.systemAccessError.targetClassUuid == "new-target-uuid"
        assert self.systemAccessError.targetClassName == "NewTarget"
        assert self.systemAccessError.targetClassId == 11
        assert self.systemAccessError.targetClassCode == 257
        assert self.systemAccessError.description == "updated"

        assert self.systemAccessError.update({"unknownKey": 1}) == False
        assert self.systemAccessError.update("not_a_dict") == False
        assert self.systemAccessError.update({"readOnly": True}) == True
        assert self.systemAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemAccessError.to_dict()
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
        assert data["checksum"] == self.systemAccessError.checksum
        assert "checksum" not in self.systemAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemAccessError(readOnly=False)
        assert target.from_dict(self.systemAccessError.to_dict()) == True
        assert target == self.systemAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemAccessError)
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
        assert self.systemAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemAccessError.uuid == "restored-uuid"
        assert self.systemAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemAccessError.checksum
        assert self.systemAccessError.restore_identity({}) == False
        assert self.systemAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemAccessError.clone()
            assert clone.uuid != self.systemAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemAccessError = self.build_systemAccessError(readOnly=True)
        assert lockedSystemAccessError.unlock() == True
        assert lockedSystemAccessError.instanceVersion == 2
        assert lockedSystemAccessError.unlock() == False
        assert lockedSystemAccessError.instanceVersion == 2
