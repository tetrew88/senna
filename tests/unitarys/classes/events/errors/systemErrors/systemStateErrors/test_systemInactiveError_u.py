"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemInactiveError import *

class Test_systemInactiveError_u(unittest.TestCase):
    """
        testing class of the SystemInactiveError

            attribute:
                systemInactiveError: class to test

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

    def build_systemInactiveError(self, readOnly: bool = False):
        return SystemInactiveError(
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
            eventType="systemInactiveError",
            event="system inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInactiveError",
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
            self.systemInactiveError = self.build_systemInactiveError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemInactiveError, SystemInactiveError)
        assert isinstance(self.systemInactiveError, SystemStateError)
        assert isinstance(self.systemInactiveError, SystemError)
        assert isinstance(self.systemInactiveError, SystemEvent)
        assert isinstance(self.systemInactiveError, ClassStateError)
        assert isinstance(self.systemInactiveError, ClassStateEvent)
        assert isinstance(self.systemInactiveError, ClassError)
        assert isinstance(self.systemInactiveError, ClassEvent)
        assert isinstance(self.systemInactiveError, Error)
        assert isinstance(self.systemInactiveError, Event)
        assert isinstance(self.systemInactiveError, MainClass)
        assert isinstance(self.systemInactiveError, Exception)

        assert self.systemInactiveError.id == 1
        assert self.systemInactiveError.stateName == "readOnly"
        assert self.systemInactiveError.oldState == "False"
        assert self.systemInactiveError.newState == "True"
        assert self.systemInactiveError.targetSystemName == "office-computer"
        assert self.systemInactiveError.targetSystemMachine == "AMD64"
        assert self.systemInactiveError.targetSystemComponentCount == 4
        assert self.systemInactiveError.targetId == 42
        assert self.systemInactiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemInactiveError.targetClassName == "TestTarget"
        assert self.systemInactiveError.targetClassId == 10
        assert self.systemInactiveError.targetClassCode == 256
        assert self.systemInactiveError.eventType == "systemInactiveError"
        assert self.systemInactiveError.event == "system inactive error"
        assert self.systemInactiveError.classType == "SystemInactiveError"
        assert self.systemInactiveError.className == "SystemInactiveError"
        assert self.systemInactiveError.isConform == True

    def test_creation(self):
        defaultSystemInactiveError = SystemInactiveError()
        assert defaultSystemInactiveError.id == 0
        assert defaultSystemInactiveError.readOnly == True
        assert defaultSystemInactiveError.stateName == "isActive"
        assert defaultSystemInactiveError.oldState == "False"
        assert defaultSystemInactiveError.newState == "True"
        assert defaultSystemInactiveError.targetSystemName == ""
        assert defaultSystemInactiveError.targetSystemMachine == ""
        assert defaultSystemInactiveError.targetSystemComponentCount == 0
        assert defaultSystemInactiveError.targetId == 0
        assert defaultSystemInactiveError.targetClassUuid == ""
        assert defaultSystemInactiveError.targetClassName == ""
        assert defaultSystemInactiveError.targetClassId == 0
        assert defaultSystemInactiveError.targetClassCode == 0
        assert defaultSystemInactiveError.eventType == "systemStateError"
        assert defaultSystemInactiveError.event == "system inactive error"
        assert defaultSystemInactiveError.eventCode == 409
        assert defaultSystemInactiveError.eventLevel == 2
        assert defaultSystemInactiveError.classType == "SystemInactiveError"
        assert defaultSystemInactiveError.className == "SystemInactiveError"
        assert defaultSystemInactiveError.isConform == True

        with self.assertRaises(SystemInactiveError):
            raise defaultSystemInactiveError
        with self.assertRaises(SystemStateError):
            raise defaultSystemInactiveError
        with self.assertRaises(SystemError):
            raise defaultSystemInactiveError
        with self.assertRaises(SystemEvent):
            raise defaultSystemInactiveError
        with self.assertRaises(ClassStateError):
            raise defaultSystemInactiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemInactiveError
        with self.assertRaises(ClassError):
            raise defaultSystemInactiveError
        with self.assertRaises(ClassEvent):
            raise defaultSystemInactiveError
        with self.assertRaises(Error):
            raise defaultSystemInactiveError
        with self.assertRaises(Event):
            raise defaultSystemInactiveError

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
                SystemInactiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemInactiveError.to_dict()
        createdSystemInactiveError = SystemInactiveError.__init_from_dict__(validDict)
        assert isinstance(createdSystemInactiveError, SystemInactiveError)
        assert createdSystemInactiveError == self.systemInactiveError
        assert createdSystemInactiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemInactiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemInactiveError = SystemInactiveError.__init_from_json__(self.systemInactiveError.to_json())
        assert isinstance(createdSystemInactiveError, SystemInactiveError)
        assert createdSystemInactiveError == self.systemInactiveError

        with self.assertRaises(TypeError):
            SystemInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemInactiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemInactiveError = SystemInactiveError.__init_from_bytes__(self.systemInactiveError.to_bytes())
        assert isinstance(createdSystemInactiveError, SystemInactiveError)
        assert createdSystemInactiveError == self.systemInactiveError

        with self.assertRaises(TypeError):
            SystemInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemInactiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemInactiveError, attributeName, newValue)
            assert getattr(self.systemInactiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemInactiveError, attributeName, badValue)
            assert getattr(self.systemInactiveError, attributeName) == newValue

            self.systemInactiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemInactiveError, attributeName, newValue)
            self.systemInactiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemInactiveError.check_attributes_conformity() == True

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
            value = getattr(self.systemInactiveError, attributeName)
            setattr(self.systemInactiveError, f"_{attributeName}", badValue)
            assert getattr(self.systemInactiveError, f"check_{attributeName}_conformity")() == False
            assert self.systemInactiveError.check_attributes_conformity() == False
            assert self.systemInactiveError.isConform == False
            assert str(self.systemInactiveError) == NOT_CONFORM_TEXT

            setattr(self.systemInactiveError, f"_{attributeName}", value)
            assert getattr(self.systemInactiveError, f"check_{attributeName}_conformity")() == True
            assert self.systemInactiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemInactiveError.set_target_from_instance(source) == True
        assert self.systemInactiveError.targetId == 55
        assert self.systemInactiveError.targetClassUuid == source.uuid
        assert self.systemInactiveError.targetClassName == source.className
        assert self.systemInactiveError.targetClassId == 12
        assert self.systemInactiveError.targetClassCode == 0x120
        assert self.systemInactiveError.targetSystemName == source.systemName
        assert self.systemInactiveError.targetSystemMachine == source.systemMachine
        assert self.systemInactiveError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInactiveError.set_target_from_instance(badSource) == False
        assert self.systemInactiveError.targetId == 55

        source._systemName = 123
        assert self.systemInactiveError.set_target_from_instance(source) == False

        self.systemInactiveError.lock()
        assert self.systemInactiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemInactiveError.set_target_from_system(source) == True
        assert self.systemInactiveError.targetId == 55
        assert self.systemInactiveError.targetClassUuid == source.uuid
        assert self.systemInactiveError.targetClassName == source.className
        assert self.systemInactiveError.targetClassId == 12
        assert self.systemInactiveError.targetClassCode == 0x120
        assert self.systemInactiveError.targetSystemName == source.systemName
        assert self.systemInactiveError.targetSystemMachine == source.systemMachine
        assert self.systemInactiveError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInactiveError.set_target_from_system(badSource) == False
        assert self.systemInactiveError.targetId == 55

        source._systemName = 123
        assert self.systemInactiveError.set_target_from_system(source) == False

        self.systemInactiveError.lock()
        assert self.systemInactiveError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemInactiveError.update({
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
        assert self.systemInactiveError.stateName == "isActive"
        assert self.systemInactiveError.oldState == "old"
        assert self.systemInactiveError.newState == "new"
        assert self.systemInactiveError.targetSystemName == "new-computer"
        assert self.systemInactiveError.targetSystemMachine == "arm64"
        assert self.systemInactiveError.targetSystemComponentCount == 5
        assert self.systemInactiveError.targetId == 43
        assert self.systemInactiveError.targetClassUuid == "new-target-uuid"
        assert self.systemInactiveError.targetClassName == "NewTarget"
        assert self.systemInactiveError.targetClassId == 11
        assert self.systemInactiveError.targetClassCode == 257
        assert self.systemInactiveError.description == "updated"

        assert self.systemInactiveError.update({"unknownKey": 1}) == False
        assert self.systemInactiveError.update("not_a_dict") == False
        assert self.systemInactiveError.update({"readOnly": True}) == True
        assert self.systemInactiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemInactiveError.to_dict()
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
        assert data["checksum"] == self.systemInactiveError.checksum
        assert "checksum" not in self.systemInactiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemInactiveError(readOnly=False)
        assert target.from_dict(self.systemInactiveError.to_dict()) == True
        assert target == self.systemInactiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemInactiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemInactiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemInactiveError)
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
        assert self.systemInactiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemInactiveError.uuid == "restored-uuid"
        assert self.systemInactiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemInactiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemInactiveError.checksum
        assert self.systemInactiveError.restore_identity({}) == False
        assert self.systemInactiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemInactiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemInactiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemInactiveError.clone()
            assert clone.uuid != self.systemInactiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemInactiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemInactiveError = self.build_systemInactiveError(readOnly=True)
        assert lockedSystemInactiveError.unlock() == True
        assert lockedSystemInactiveError.instanceVersion == 2
        assert lockedSystemInactiveError.unlock() == False
        assert lockedSystemInactiveError.instanceVersion == 2
