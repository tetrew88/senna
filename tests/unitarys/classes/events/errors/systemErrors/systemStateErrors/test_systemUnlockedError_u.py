"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemUnlockedError import *

class Test_systemUnlockedError_u(unittest.TestCase):
    """
        testing class of the SystemUnlockedError

            attribute:
                systemUnlockedError: class to test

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

    def build_systemUnlockedError(self, readOnly: bool = False):
        return SystemUnlockedError(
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
            eventType="systemUnlockedError",
            event="system unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemUnlockedError",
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
            self.systemUnlockedError = self.build_systemUnlockedError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemUnlockedError, SystemUnlockedError)
        assert isinstance(self.systemUnlockedError, SystemStateError)
        assert isinstance(self.systemUnlockedError, SystemError)
        assert isinstance(self.systemUnlockedError, SystemEvent)
        assert isinstance(self.systemUnlockedError, ClassStateError)
        assert isinstance(self.systemUnlockedError, ClassStateEvent)
        assert isinstance(self.systemUnlockedError, ClassError)
        assert isinstance(self.systemUnlockedError, ClassEvent)
        assert isinstance(self.systemUnlockedError, Error)
        assert isinstance(self.systemUnlockedError, Event)
        assert isinstance(self.systemUnlockedError, MainClass)
        assert isinstance(self.systemUnlockedError, Exception)

        assert self.systemUnlockedError.id == 1
        assert self.systemUnlockedError.stateName == "readOnly"
        assert self.systemUnlockedError.oldState == "False"
        assert self.systemUnlockedError.newState == "True"
        assert self.systemUnlockedError.targetSystemName == "office-computer"
        assert self.systemUnlockedError.targetSystemMachine == "AMD64"
        assert self.systemUnlockedError.targetSystemComponentCount == 4
        assert self.systemUnlockedError.targetId == 42
        assert self.systemUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemUnlockedError.targetClassName == "TestTarget"
        assert self.systemUnlockedError.targetClassId == 10
        assert self.systemUnlockedError.targetClassCode == 256
        assert self.systemUnlockedError.eventType == "systemUnlockedError"
        assert self.systemUnlockedError.event == "system unlocked error"
        assert self.systemUnlockedError.classType == "SystemUnlockedError"
        assert self.systemUnlockedError.className == "SystemUnlockedError"
        assert self.systemUnlockedError.isConform == True

    def test_creation(self):
        defaultSystemUnlockedError = SystemUnlockedError()
        assert defaultSystemUnlockedError.id == 0
        assert defaultSystemUnlockedError.readOnly == True
        assert defaultSystemUnlockedError.stateName == "readOnly"
        assert defaultSystemUnlockedError.oldState == "False"
        assert defaultSystemUnlockedError.newState == "True"
        assert defaultSystemUnlockedError.targetSystemName == ""
        assert defaultSystemUnlockedError.targetSystemMachine == ""
        assert defaultSystemUnlockedError.targetSystemComponentCount == 0
        assert defaultSystemUnlockedError.targetId == 0
        assert defaultSystemUnlockedError.targetClassUuid == ""
        assert defaultSystemUnlockedError.targetClassName == ""
        assert defaultSystemUnlockedError.targetClassId == 0
        assert defaultSystemUnlockedError.targetClassCode == 0
        assert defaultSystemUnlockedError.eventType == "systemStateError"
        assert defaultSystemUnlockedError.event == "system unlocked error"
        assert defaultSystemUnlockedError.eventCode == 409
        assert defaultSystemUnlockedError.eventLevel == 2
        assert defaultSystemUnlockedError.classType == "SystemUnlockedError"
        assert defaultSystemUnlockedError.className == "SystemUnlockedError"
        assert defaultSystemUnlockedError.isConform == True

        with self.assertRaises(SystemUnlockedError):
            raise defaultSystemUnlockedError
        with self.assertRaises(SystemStateError):
            raise defaultSystemUnlockedError
        with self.assertRaises(SystemError):
            raise defaultSystemUnlockedError
        with self.assertRaises(SystemEvent):
            raise defaultSystemUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemUnlockedError
        with self.assertRaises(ClassError):
            raise defaultSystemUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemUnlockedError
        with self.assertRaises(Error):
            raise defaultSystemUnlockedError
        with self.assertRaises(Event):
            raise defaultSystemUnlockedError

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
                SystemUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemUnlockedError.to_dict()
        createdSystemUnlockedError = SystemUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemUnlockedError, SystemUnlockedError)
        assert createdSystemUnlockedError == self.systemUnlockedError
        assert createdSystemUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemUnlockedError = SystemUnlockedError.__init_from_json__(self.systemUnlockedError.to_json())
        assert isinstance(createdSystemUnlockedError, SystemUnlockedError)
        assert createdSystemUnlockedError == self.systemUnlockedError

        with self.assertRaises(TypeError):
            SystemUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemUnlockedError = SystemUnlockedError.__init_from_bytes__(self.systemUnlockedError.to_bytes())
        assert isinstance(createdSystemUnlockedError, SystemUnlockedError)
        assert createdSystemUnlockedError == self.systemUnlockedError

        with self.assertRaises(TypeError):
            SystemUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemUnlockedError, attributeName, newValue)
            assert getattr(self.systemUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemUnlockedError, attributeName, badValue)
            assert getattr(self.systemUnlockedError, attributeName) == newValue

            self.systemUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemUnlockedError, attributeName, newValue)
            self.systemUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemUnlockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemUnlockedError, attributeName)
            setattr(self.systemUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemUnlockedError.check_attributes_conformity() == False
            assert self.systemUnlockedError.isConform == False
            assert str(self.systemUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.systemUnlockedError, f"_{attributeName}", value)
            assert getattr(self.systemUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemUnlockedError.set_target_from_instance(source) == True
        assert self.systemUnlockedError.targetId == 55
        assert self.systemUnlockedError.targetClassUuid == source.uuid
        assert self.systemUnlockedError.targetClassName == source.className
        assert self.systemUnlockedError.targetClassId == 12
        assert self.systemUnlockedError.targetClassCode == 0x120
        assert self.systemUnlockedError.targetSystemName == source.systemName
        assert self.systemUnlockedError.targetSystemMachine == source.systemMachine
        assert self.systemUnlockedError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemUnlockedError.set_target_from_instance(badSource) == False
        assert self.systemUnlockedError.targetId == 55

        source._systemName = 123
        assert self.systemUnlockedError.set_target_from_instance(source) == False

        self.systemUnlockedError.lock()
        assert self.systemUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemUnlockedError.set_target_from_system(source) == True
        assert self.systemUnlockedError.targetId == 55
        assert self.systemUnlockedError.targetClassUuid == source.uuid
        assert self.systemUnlockedError.targetClassName == source.className
        assert self.systemUnlockedError.targetClassId == 12
        assert self.systemUnlockedError.targetClassCode == 0x120
        assert self.systemUnlockedError.targetSystemName == source.systemName
        assert self.systemUnlockedError.targetSystemMachine == source.systemMachine
        assert self.systemUnlockedError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemUnlockedError.set_target_from_system(badSource) == False
        assert self.systemUnlockedError.targetId == 55

        source._systemName = 123
        assert self.systemUnlockedError.set_target_from_system(source) == False

        self.systemUnlockedError.lock()
        assert self.systemUnlockedError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemUnlockedError.update({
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
        assert self.systemUnlockedError.stateName == "isActive"
        assert self.systemUnlockedError.oldState == "old"
        assert self.systemUnlockedError.newState == "new"
        assert self.systemUnlockedError.targetSystemName == "new-computer"
        assert self.systemUnlockedError.targetSystemMachine == "arm64"
        assert self.systemUnlockedError.targetSystemComponentCount == 5
        assert self.systemUnlockedError.targetId == 43
        assert self.systemUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.systemUnlockedError.targetClassName == "NewTarget"
        assert self.systemUnlockedError.targetClassId == 11
        assert self.systemUnlockedError.targetClassCode == 257
        assert self.systemUnlockedError.description == "updated"

        assert self.systemUnlockedError.update({"unknownKey": 1}) == False
        assert self.systemUnlockedError.update("not_a_dict") == False
        assert self.systemUnlockedError.update({"readOnly": True}) == True
        assert self.systemUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemUnlockedError.to_dict()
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
        assert data["checksum"] == self.systemUnlockedError.checksum
        assert "checksum" not in self.systemUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemUnlockedError(readOnly=False)
        assert target.from_dict(self.systemUnlockedError.to_dict()) == True
        assert target == self.systemUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemUnlockedError)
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
        assert self.systemUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemUnlockedError.uuid == "restored-uuid"
        assert self.systemUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemUnlockedError.checksum
        assert self.systemUnlockedError.restore_identity({}) == False
        assert self.systemUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemUnlockedError.clone()
            assert clone.uuid != self.systemUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemUnlockedError = self.build_systemUnlockedError(readOnly=True)
        assert lockedSystemUnlockedError.unlock() == True
        assert lockedSystemUnlockedError.instanceVersion == 2
        assert lockedSystemUnlockedError.unlock() == False
        assert lockedSystemUnlockedError.instanceVersion == 2
