"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemStateError import *

class Test_systemStateError_u(unittest.TestCase):
    """
        testing class of the SystemStateError

            attribute:
                systemStateError: class to test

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

    def build_systemStateError(self, readOnly: bool = False):
        return SystemStateError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemStateError",
            event="system state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStateError",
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
            self.systemStateError = self.build_systemStateError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStateError, SystemStateError)
        assert isinstance(self.systemStateError, SystemError)
        assert isinstance(self.systemStateError, SystemEvent)
        assert isinstance(self.systemStateError, ClassStateError)
        assert isinstance(self.systemStateError, ClassStateEvent)
        assert isinstance(self.systemStateError, ClassError)
        assert isinstance(self.systemStateError, ClassEvent)
        assert isinstance(self.systemStateError, Error)
        assert isinstance(self.systemStateError, Event)
        assert isinstance(self.systemStateError, MainClass)
        assert isinstance(self.systemStateError, Exception)

        assert self.systemStateError.id == 1
        assert self.systemStateError.stateName == "readOnly"
        assert self.systemStateError.oldState == "False"
        assert self.systemStateError.newState == "True"
        assert self.systemStateError.targetSystemName == "office-computer"
        assert self.systemStateError.targetSystemMachine == "AMD64"
        assert self.systemStateError.targetSystemComponentCount == 4
        assert self.systemStateError.targetId == 42
        assert self.systemStateError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStateError.targetClassName == "TestTarget"
        assert self.systemStateError.targetClassId == 10
        assert self.systemStateError.targetClassCode == 256
        assert self.systemStateError.eventType == "systemStateError"
        assert self.systemStateError.event == "system state error"
        assert self.systemStateError.classType == "SystemStateError"
        assert self.systemStateError.className == "SystemStateError"
        assert self.systemStateError.isConform == True

    def test_creation(self):
        defaultSystemStateError = SystemStateError()
        assert defaultSystemStateError.id == 0
        assert defaultSystemStateError.readOnly == True
        assert defaultSystemStateError.stateName == ""
        assert defaultSystemStateError.oldState == ""
        assert defaultSystemStateError.newState == ""
        assert defaultSystemStateError.targetSystemName == ""
        assert defaultSystemStateError.targetSystemMachine == ""
        assert defaultSystemStateError.targetSystemComponentCount == 0
        assert defaultSystemStateError.targetId == 0
        assert defaultSystemStateError.targetClassUuid == ""
        assert defaultSystemStateError.targetClassName == ""
        assert defaultSystemStateError.targetClassId == 0
        assert defaultSystemStateError.targetClassCode == 0
        assert defaultSystemStateError.eventType == "systemStateError"
        assert defaultSystemStateError.event == "system state error"
        assert defaultSystemStateError.eventCode == 0
        assert defaultSystemStateError.eventLevel == 0
        assert defaultSystemStateError.classType == "SystemStateError"
        assert defaultSystemStateError.className == "SystemStateError"
        assert defaultSystemStateError.isConform == True

        with self.assertRaises(SystemStateError):
            raise defaultSystemStateError
        with self.assertRaises(SystemError):
            raise defaultSystemStateError
        with self.assertRaises(SystemEvent):
            raise defaultSystemStateError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStateError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStateError
        with self.assertRaises(ClassError):
            raise defaultSystemStateError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStateError
        with self.assertRaises(Error):
            raise defaultSystemStateError
        with self.assertRaises(Event):
            raise defaultSystemStateError

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemStateError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStateError.to_dict()
        createdSystemStateError = SystemStateError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStateError, SystemStateError)
        assert createdSystemStateError == self.systemStateError
        assert createdSystemStateError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStateError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStateError = SystemStateError.__init_from_json__(self.systemStateError.to_json())
        assert isinstance(createdSystemStateError, SystemStateError)
        assert createdSystemStateError == self.systemStateError

        with self.assertRaises(TypeError):
            SystemStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStateError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStateError = SystemStateError.__init_from_bytes__(self.systemStateError.to_bytes())
        assert isinstance(createdSystemStateError, SystemStateError)
        assert createdSystemStateError == self.systemStateError

        with self.assertRaises(TypeError):
            SystemStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStateError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemStateError, attributeName, newValue)
            assert getattr(self.systemStateError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStateError, attributeName, badValue)
            assert getattr(self.systemStateError, attributeName) == newValue

            self.systemStateError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStateError, attributeName, newValue)
            self.systemStateError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStateError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemStateError, attributeName)
            setattr(self.systemStateError, f"_{attributeName}", badValue)
            assert getattr(self.systemStateError, f"check_{attributeName}_conformity")() == False
            assert self.systemStateError.check_attributes_conformity() == False
            assert self.systemStateError.isConform == False
            assert str(self.systemStateError) == NOT_CONFORM_TEXT

            setattr(self.systemStateError, f"_{attributeName}", value)
            assert getattr(self.systemStateError, f"check_{attributeName}_conformity")() == True
            assert self.systemStateError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStateError.set_target_from_instance(source) == True
        assert self.systemStateError.targetId == 55
        assert self.systemStateError.targetClassUuid == source.uuid
        assert self.systemStateError.targetClassName == source.className
        assert self.systemStateError.targetClassId == 12
        assert self.systemStateError.targetClassCode == 0x120
        assert self.systemStateError.targetSystemName == source.systemName
        assert self.systemStateError.targetSystemMachine == source.systemMachine
        assert self.systemStateError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStateError.set_target_from_instance(badSource) == False
        assert self.systemStateError.targetId == 55

        source._systemName = 123
        assert self.systemStateError.set_target_from_instance(source) == False

        self.systemStateError.lock()
        assert self.systemStateError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemStateError.set_target_from_system(source) == True
        assert self.systemStateError.targetId == 55
        assert self.systemStateError.targetClassUuid == source.uuid
        assert self.systemStateError.targetClassName == source.className
        assert self.systemStateError.targetClassId == 12
        assert self.systemStateError.targetClassCode == 0x120
        assert self.systemStateError.targetSystemName == source.systemName
        assert self.systemStateError.targetSystemMachine == source.systemMachine
        assert self.systemStateError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStateError.set_target_from_system(badSource) == False
        assert self.systemStateError.targetId == 55

        source._systemName = 123
        assert self.systemStateError.set_target_from_system(source) == False

        self.systemStateError.lock()
        assert self.systemStateError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStateError.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemStateError.stateName == "isActive"
        assert self.systemStateError.oldState == "old"
        assert self.systemStateError.newState == "new"
        assert self.systemStateError.targetSystemName == "new-computer"
        assert self.systemStateError.targetSystemMachine == "arm64"
        assert self.systemStateError.targetSystemComponentCount == 5
        assert self.systemStateError.targetId == 43
        assert self.systemStateError.targetClassUuid == "new-target-uuid"
        assert self.systemStateError.targetClassName == "NewTarget"
        assert self.systemStateError.targetClassId == 11
        assert self.systemStateError.targetClassCode == 257
        assert self.systemStateError.description == "updated"

        assert self.systemStateError.update({"unknownKey": 1}) == False
        assert self.systemStateError.update("not_a_dict") == False
        assert self.systemStateError.update({"readOnly": True}) == True
        assert self.systemStateError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStateError.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemStateError.checksum
        assert "checksum" not in self.systemStateError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStateError(readOnly=False)
        assert target.from_dict(self.systemStateError.to_dict()) == True
        assert target == self.systemStateError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStateError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStateError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStateError)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemStateError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStateError.uuid == "restored-uuid"
        assert self.systemStateError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStateError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStateError.checksum
        assert self.systemStateError.restore_identity({}) == False
        assert self.systemStateError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStateError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStateError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStateError.clone()
            assert clone.uuid != self.systemStateError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStateError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStateError = self.build_systemStateError(readOnly=True)
        assert lockedSystemStateError.unlock() == True
        assert lockedSystemStateError.instanceVersion == 2
        assert lockedSystemStateError.unlock() == False
        assert lockedSystemStateError.instanceVersion == 2
