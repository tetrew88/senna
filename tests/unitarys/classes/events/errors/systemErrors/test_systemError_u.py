"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemError import *

class Test_systemError_u(unittest.TestCase):
    """
        testing class of the SystemError

            attribute:
                systemError: class to test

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

    def build_systemError(self, readOnly: bool = False):
        return SystemError(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemError",
            event="system error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemError",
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
            self.systemError = self.build_systemError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemError, SystemError)
        assert isinstance(self.systemError, ClassError)
        assert isinstance(self.systemError, Error)
        assert isinstance(self.systemError, SystemEvent)
        assert isinstance(self.systemError, ClassEvent)
        assert isinstance(self.systemError, Event)
        assert isinstance(self.systemError, MainClass)
        assert isinstance(self.systemError, Exception)

        assert self.systemError.id == 1
        assert self.systemError.targetSystemName == "office-computer"
        assert self.systemError.targetSystemMachine == "AMD64"
        assert self.systemError.targetSystemComponentCount == 4
        assert self.systemError.targetId == 42
        assert self.systemError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemError.targetClassName == "TestTarget"
        assert self.systemError.targetClassId == 10
        assert self.systemError.targetClassCode == 256
        assert self.systemError.eventType == "systemError"
        assert self.systemError.event == "system error"
        assert self.systemError.classType == "SystemError"
        assert self.systemError.className == "SystemError"
        assert self.systemError.isConform == True

    def test_creation(self):
        defaultSystemError = SystemError()
        assert defaultSystemError.id == 0
        assert defaultSystemError.readOnly == True
        assert defaultSystemError.targetSystemName == ""
        assert defaultSystemError.targetSystemMachine == ""
        assert defaultSystemError.targetSystemComponentCount == 0
        assert defaultSystemError.targetId == 0
        assert defaultSystemError.targetClassUuid == ""
        assert defaultSystemError.targetClassName == ""
        assert defaultSystemError.targetClassId == 0
        assert defaultSystemError.targetClassCode == 0
        assert defaultSystemError.eventType == "systemError"
        assert defaultSystemError.event == "system error"
        assert defaultSystemError.eventCode == 0
        assert defaultSystemError.eventLevel == 0
        assert defaultSystemError.classType == "SystemError"
        assert defaultSystemError.className == "SystemError"
        assert defaultSystemError.isConform == True

        with self.assertRaises(SystemError):
            raise defaultSystemError
        with self.assertRaises(ClassError):
            raise defaultSystemError
        with self.assertRaises(Error):
            raise defaultSystemError
        with self.assertRaises(SystemEvent):
            raise defaultSystemError
        with self.assertRaises(ClassEvent):
            raise defaultSystemError
        with self.assertRaises(Event):
            raise defaultSystemError

        for attributeName, badValue in [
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
                SystemError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemError.to_dict()
        createdSystemError = SystemError.__init_from_dict__(validDict)
        assert isinstance(createdSystemError, SystemError)
        assert createdSystemError == self.systemError
        assert createdSystemError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemError = SystemError.__init_from_json__(self.systemError.to_json())
        assert isinstance(createdSystemError, SystemError)
        assert createdSystemError == self.systemError

        with self.assertRaises(TypeError):
            SystemError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemError = SystemError.__init_from_bytes__(self.systemError.to_bytes())
        assert isinstance(createdSystemError, SystemError)
        assert createdSystemError == self.systemError

        with self.assertRaises(TypeError):
            SystemError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemError, attributeName, newValue)
            assert getattr(self.systemError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemError, attributeName, badValue)
            assert getattr(self.systemError, attributeName) == newValue

            self.systemError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemError, attributeName, newValue)
            self.systemError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemError, attributeName)
            setattr(self.systemError, f"_{attributeName}", badValue)
            assert getattr(self.systemError, f"check_{attributeName}_conformity")() == False
            assert self.systemError.check_attributes_conformity() == False
            assert self.systemError.isConform == False
            assert str(self.systemError) == NOT_CONFORM_TEXT

            setattr(self.systemError, f"_{attributeName}", value)
            assert getattr(self.systemError, f"check_{attributeName}_conformity")() == True
            assert self.systemError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemError.set_target_from_instance(source) == True
        assert self.systemError.targetId == 55
        assert self.systemError.targetClassUuid == source.uuid
        assert self.systemError.targetClassName == source.className
        assert self.systemError.targetClassId == 12
        assert self.systemError.targetClassCode == 0x120
        assert self.systemError.targetSystemName == source.systemName
        assert self.systemError.targetSystemMachine == source.systemMachine
        assert self.systemError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemError.set_target_from_instance(badSource) == False
        assert self.systemError.targetId == 55

        source._systemName = 123
        assert self.systemError.set_target_from_instance(source) == False

        self.systemError.lock()
        assert self.systemError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemError.set_target_from_system(source) == True
        assert self.systemError.targetId == 55
        assert self.systemError.targetClassUuid == source.uuid
        assert self.systemError.targetClassName == source.className
        assert self.systemError.targetClassId == 12
        assert self.systemError.targetClassCode == 0x120
        assert self.systemError.targetSystemName == source.systemName
        assert self.systemError.targetSystemMachine == source.systemMachine
        assert self.systemError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemError.set_target_from_system(badSource) == False
        assert self.systemError.targetId == 55

        source._systemName = 123
        assert self.systemError.set_target_from_system(source) == False

        self.systemError.lock()
        assert self.systemError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemError.update({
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
        assert self.systemError.targetSystemName == "new-computer"
        assert self.systemError.targetSystemMachine == "arm64"
        assert self.systemError.targetSystemComponentCount == 5
        assert self.systemError.targetId == 43
        assert self.systemError.targetClassUuid == "new-target-uuid"
        assert self.systemError.targetClassName == "NewTarget"
        assert self.systemError.targetClassId == 11
        assert self.systemError.targetClassCode == 257
        assert self.systemError.description == "updated"

        assert self.systemError.update({"unknownKey": 1}) == False
        assert self.systemError.update("not_a_dict") == False
        assert self.systemError.update({"readOnly": True}) == True
        assert self.systemError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemError.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemError.checksum
        assert "checksum" not in self.systemError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemError(readOnly=False)
        assert target.from_dict(self.systemError.to_dict()) == True
        assert target == self.systemError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemError)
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
        assert self.systemError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemError.uuid == "restored-uuid"
        assert self.systemError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemError.checksum
        assert self.systemError.restore_identity({}) == False
        assert self.systemError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemError.clone()
            assert clone.uuid != self.systemError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemError = self.build_systemError(readOnly=True)
        assert lockedSystemError.unlock() == True
        assert lockedSystemError.instanceVersion == 2
        assert lockedSystemError.unlock() == False
        assert lockedSystemError.instanceVersion == 2
