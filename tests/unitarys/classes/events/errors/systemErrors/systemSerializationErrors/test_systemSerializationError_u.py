"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.systemSerializationError import *

class Test_systemSerializationError_u(unittest.TestCase):
    """
        testing class of the SystemSerializationError

            attribute:
                systemSerializationError: class to test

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

    def build_systemSerializationError(self, readOnly: bool = False):
        return SystemSerializationError(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemSerializationError",
            event="system serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerializationError",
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
            self.systemSerializationError = self.build_systemSerializationError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemSerializationError, SystemSerializationError)
        assert isinstance(self.systemSerializationError, SystemError)
        assert isinstance(self.systemSerializationError, SystemEvent)
        assert isinstance(self.systemSerializationError, ClassSerializationError)
        assert isinstance(self.systemSerializationError, ClassSerializationEvent)
        assert isinstance(self.systemSerializationError, ClassError)
        assert isinstance(self.systemSerializationError, ClassEvent)
        assert isinstance(self.systemSerializationError, Error)
        assert isinstance(self.systemSerializationError, Event)
        assert isinstance(self.systemSerializationError, MainClass)
        assert isinstance(self.systemSerializationError, Exception)

        assert self.systemSerializationError.id == 1
        assert self.systemSerializationError.serializationFormat == "json"
        assert self.systemSerializationError.targetSystemName == "office-computer"
        assert self.systemSerializationError.targetSystemMachine == "AMD64"
        assert self.systemSerializationError.targetSystemComponentCount == 4
        assert self.systemSerializationError.targetId == 42
        assert self.systemSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemSerializationError.targetClassName == "TestTarget"
        assert self.systemSerializationError.targetClassId == 10
        assert self.systemSerializationError.targetClassCode == 256
        assert self.systemSerializationError.eventType == "systemSerializationError"
        assert self.systemSerializationError.event == "system serialization error"
        assert self.systemSerializationError.classType == "SystemSerializationError"
        assert self.systemSerializationError.className == "SystemSerializationError"
        assert self.systemSerializationError.isConform == True

    def test_creation(self):
        defaultSystemSerializationError = SystemSerializationError()
        assert defaultSystemSerializationError.id == 0
        assert defaultSystemSerializationError.readOnly == True
        assert defaultSystemSerializationError.serializationFormat == "json"
        assert defaultSystemSerializationError.targetSystemName == ""
        assert defaultSystemSerializationError.targetSystemMachine == ""
        assert defaultSystemSerializationError.targetSystemComponentCount == 0
        assert defaultSystemSerializationError.targetId == 0
        assert defaultSystemSerializationError.targetClassUuid == ""
        assert defaultSystemSerializationError.targetClassName == ""
        assert defaultSystemSerializationError.targetClassId == 0
        assert defaultSystemSerializationError.targetClassCode == 0
        assert defaultSystemSerializationError.eventType == "systemSerializationError"
        assert defaultSystemSerializationError.event == "system serialization error"
        assert defaultSystemSerializationError.eventCode == 500
        assert defaultSystemSerializationError.eventLevel == 2
        assert defaultSystemSerializationError.classType == "SystemSerializationError"
        assert defaultSystemSerializationError.className == "SystemSerializationError"
        assert defaultSystemSerializationError.isConform == True

        with self.assertRaises(SystemSerializationError):
            raise defaultSystemSerializationError
        with self.assertRaises(SystemError):
            raise defaultSystemSerializationError
        with self.assertRaises(SystemEvent):
            raise defaultSystemSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultSystemSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemSerializationError
        with self.assertRaises(ClassError):
            raise defaultSystemSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultSystemSerializationError
        with self.assertRaises(Error):
            raise defaultSystemSerializationError
        with self.assertRaises(Event):
            raise defaultSystemSerializationError

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                SystemSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemSerializationError.to_dict()
        createdSystemSerializationError = SystemSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdSystemSerializationError, SystemSerializationError)
        assert createdSystemSerializationError == self.systemSerializationError
        assert createdSystemSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemSerializationError = SystemSerializationError.__init_from_json__(self.systemSerializationError.to_json())
        assert isinstance(createdSystemSerializationError, SystemSerializationError)
        assert createdSystemSerializationError == self.systemSerializationError

        with self.assertRaises(TypeError):
            SystemSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemSerializationError = SystemSerializationError.__init_from_bytes__(self.systemSerializationError.to_bytes())
        assert isinstance(createdSystemSerializationError, SystemSerializationError)
        assert createdSystemSerializationError == self.systemSerializationError

        with self.assertRaises(TypeError):
            SystemSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemSerializationError, attributeName, newValue)
            assert getattr(self.systemSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemSerializationError, attributeName, badValue)
            assert getattr(self.systemSerializationError, attributeName) == newValue

            self.systemSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemSerializationError, attributeName, newValue)
            self.systemSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemSerializationError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemSerializationError, attributeName)
            setattr(self.systemSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.systemSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.systemSerializationError.check_attributes_conformity() == False
            assert self.systemSerializationError.isConform == False
            assert str(self.systemSerializationError) == NOT_CONFORM_TEXT

            setattr(self.systemSerializationError, f"_{attributeName}", value)
            assert getattr(self.systemSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.systemSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemSerializationError.set_target_from_instance(source) == True
        assert self.systemSerializationError.targetId == 55
        assert self.systemSerializationError.targetClassUuid == source.uuid
        assert self.systemSerializationError.targetClassName == source.className
        assert self.systemSerializationError.targetClassId == 12
        assert self.systemSerializationError.targetClassCode == 0x120
        assert self.systemSerializationError.targetSystemName == source.systemName
        assert self.systemSerializationError.targetSystemMachine == source.systemMachine
        assert self.systemSerializationError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerializationError.set_target_from_instance(badSource) == False
        assert self.systemSerializationError.targetId == 55

        source._systemName = 123
        assert self.systemSerializationError.set_target_from_instance(source) == False

        self.systemSerializationError.lock()
        assert self.systemSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemSerializationError.set_target_from_system(source) == True
        assert self.systemSerializationError.targetId == 55
        assert self.systemSerializationError.targetClassUuid == source.uuid
        assert self.systemSerializationError.targetClassName == source.className
        assert self.systemSerializationError.targetClassId == 12
        assert self.systemSerializationError.targetClassCode == 0x120
        assert self.systemSerializationError.targetSystemName == source.systemName
        assert self.systemSerializationError.targetSystemMachine == source.systemMachine
        assert self.systemSerializationError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerializationError.set_target_from_system(badSource) == False
        assert self.systemSerializationError.targetId == 55

        source._systemName = 123
        assert self.systemSerializationError.set_target_from_system(source) == False

        self.systemSerializationError.lock()
        assert self.systemSerializationError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemSerializationError.update({
            "serializationFormat": "bytes",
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
        assert self.systemSerializationError.serializationFormat == "bytes"
        assert self.systemSerializationError.targetSystemName == "new-computer"
        assert self.systemSerializationError.targetSystemMachine == "arm64"
        assert self.systemSerializationError.targetSystemComponentCount == 5
        assert self.systemSerializationError.targetId == 43
        assert self.systemSerializationError.targetClassUuid == "new-target-uuid"
        assert self.systemSerializationError.targetClassName == "NewTarget"
        assert self.systemSerializationError.targetClassId == 11
        assert self.systemSerializationError.targetClassCode == 257
        assert self.systemSerializationError.description == "updated"

        assert self.systemSerializationError.update({"unknownKey": 1}) == False
        assert self.systemSerializationError.update("not_a_dict") == False
        assert self.systemSerializationError.update({"readOnly": True}) == True
        assert self.systemSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemSerializationError.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemSerializationError.checksum
        assert "checksum" not in self.systemSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemSerializationError(readOnly=False)
        assert target.from_dict(self.systemSerializationError.to_dict()) == True
        assert target == self.systemSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemSerializationError)
        assert "serializationFormat: json" in text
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
        assert self.systemSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemSerializationError.uuid == "restored-uuid"
        assert self.systemSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemSerializationError.checksum
        assert self.systemSerializationError.restore_identity({}) == False
        assert self.systemSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemSerializationError.clone()
            assert clone.uuid != self.systemSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemSerializationError = self.build_systemSerializationError(readOnly=True)
        assert lockedSystemSerializationError.unlock() == True
        assert lockedSystemSerializationError.instanceVersion == 2
        assert lockedSystemSerializationError.unlock() == False
        assert lockedSystemSerializationError.instanceVersion == 2
