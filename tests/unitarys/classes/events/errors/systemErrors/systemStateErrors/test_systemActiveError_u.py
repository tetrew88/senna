"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemActiveError import *

class Test_systemActiveError_u(unittest.TestCase):
    """
        testing class of the SystemActiveError

            attribute:
                systemActiveError: class to test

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

    def build_systemActiveError(self, readOnly: bool = False):
        return SystemActiveError(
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
            eventType="systemActiveError",
            event="system active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemActiveError",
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
            self.systemActiveError = self.build_systemActiveError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemActiveError, SystemActiveError)
        assert isinstance(self.systemActiveError, SystemStateError)
        assert isinstance(self.systemActiveError, SystemError)
        assert isinstance(self.systemActiveError, SystemEvent)
        assert isinstance(self.systemActiveError, ClassStateError)
        assert isinstance(self.systemActiveError, ClassStateEvent)
        assert isinstance(self.systemActiveError, ClassError)
        assert isinstance(self.systemActiveError, ClassEvent)
        assert isinstance(self.systemActiveError, Error)
        assert isinstance(self.systemActiveError, Event)
        assert isinstance(self.systemActiveError, MainClass)
        assert isinstance(self.systemActiveError, Exception)

        assert self.systemActiveError.id == 1
        assert self.systemActiveError.stateName == "readOnly"
        assert self.systemActiveError.oldState == "False"
        assert self.systemActiveError.newState == "True"
        assert self.systemActiveError.targetSystemName == "office-computer"
        assert self.systemActiveError.targetSystemMachine == "AMD64"
        assert self.systemActiveError.targetSystemComponentCount == 4
        assert self.systemActiveError.targetId == 42
        assert self.systemActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemActiveError.targetClassName == "TestTarget"
        assert self.systemActiveError.targetClassId == 10
        assert self.systemActiveError.targetClassCode == 256
        assert self.systemActiveError.eventType == "systemActiveError"
        assert self.systemActiveError.event == "system active error"
        assert self.systemActiveError.classType == "SystemActiveError"
        assert self.systemActiveError.className == "SystemActiveError"
        assert self.systemActiveError.isConform == True

    def test_creation(self):
        defaultSystemActiveError = SystemActiveError()
        assert defaultSystemActiveError.id == 0
        assert defaultSystemActiveError.readOnly == True
        assert defaultSystemActiveError.stateName == "isActive"
        assert defaultSystemActiveError.oldState == "True"
        assert defaultSystemActiveError.newState == "False"
        assert defaultSystemActiveError.targetSystemName == ""
        assert defaultSystemActiveError.targetSystemMachine == ""
        assert defaultSystemActiveError.targetSystemComponentCount == 0
        assert defaultSystemActiveError.targetId == 0
        assert defaultSystemActiveError.targetClassUuid == ""
        assert defaultSystemActiveError.targetClassName == ""
        assert defaultSystemActiveError.targetClassId == 0
        assert defaultSystemActiveError.targetClassCode == 0
        assert defaultSystemActiveError.eventType == "systemStateError"
        assert defaultSystemActiveError.event == "system active error"
        assert defaultSystemActiveError.eventCode == 409
        assert defaultSystemActiveError.eventLevel == 2
        assert defaultSystemActiveError.classType == "SystemActiveError"
        assert defaultSystemActiveError.className == "SystemActiveError"
        assert defaultSystemActiveError.isConform == True

        with self.assertRaises(SystemActiveError):
            raise defaultSystemActiveError
        with self.assertRaises(SystemStateError):
            raise defaultSystemActiveError
        with self.assertRaises(SystemError):
            raise defaultSystemActiveError
        with self.assertRaises(SystemEvent):
            raise defaultSystemActiveError
        with self.assertRaises(ClassStateError):
            raise defaultSystemActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemActiveError
        with self.assertRaises(ClassError):
            raise defaultSystemActiveError
        with self.assertRaises(ClassEvent):
            raise defaultSystemActiveError
        with self.assertRaises(Error):
            raise defaultSystemActiveError
        with self.assertRaises(Event):
            raise defaultSystemActiveError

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
                SystemActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemActiveError.to_dict()
        createdSystemActiveError = SystemActiveError.__init_from_dict__(validDict)
        assert isinstance(createdSystemActiveError, SystemActiveError)
        assert createdSystemActiveError == self.systemActiveError
        assert createdSystemActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemActiveError = SystemActiveError.__init_from_json__(self.systemActiveError.to_json())
        assert isinstance(createdSystemActiveError, SystemActiveError)
        assert createdSystemActiveError == self.systemActiveError

        with self.assertRaises(TypeError):
            SystemActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemActiveError = SystemActiveError.__init_from_bytes__(self.systemActiveError.to_bytes())
        assert isinstance(createdSystemActiveError, SystemActiveError)
        assert createdSystemActiveError == self.systemActiveError

        with self.assertRaises(TypeError):
            SystemActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemActiveError, attributeName, newValue)
            assert getattr(self.systemActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemActiveError, attributeName, badValue)
            assert getattr(self.systemActiveError, attributeName) == newValue

            self.systemActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemActiveError, attributeName, newValue)
            self.systemActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemActiveError.check_attributes_conformity() == True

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
            value = getattr(self.systemActiveError, attributeName)
            setattr(self.systemActiveError, f"_{attributeName}", badValue)
            assert getattr(self.systemActiveError, f"check_{attributeName}_conformity")() == False
            assert self.systemActiveError.check_attributes_conformity() == False
            assert self.systemActiveError.isConform == False
            assert str(self.systemActiveError) == NOT_CONFORM_TEXT

            setattr(self.systemActiveError, f"_{attributeName}", value)
            assert getattr(self.systemActiveError, f"check_{attributeName}_conformity")() == True
            assert self.systemActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemActiveError.set_target_from_instance(source) == True
        assert self.systemActiveError.targetId == 55
        assert self.systemActiveError.targetClassUuid == source.uuid
        assert self.systemActiveError.targetClassName == source.className
        assert self.systemActiveError.targetClassId == 12
        assert self.systemActiveError.targetClassCode == 0x120
        assert self.systemActiveError.targetSystemName == source.systemName
        assert self.systemActiveError.targetSystemMachine == source.systemMachine
        assert self.systemActiveError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemActiveError.set_target_from_instance(badSource) == False
        assert self.systemActiveError.targetId == 55

        source._systemName = 123
        assert self.systemActiveError.set_target_from_instance(source) == False

        self.systemActiveError.lock()
        assert self.systemActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemActiveError.set_target_from_system(source) == True
        assert self.systemActiveError.targetId == 55
        assert self.systemActiveError.targetClassUuid == source.uuid
        assert self.systemActiveError.targetClassName == source.className
        assert self.systemActiveError.targetClassId == 12
        assert self.systemActiveError.targetClassCode == 0x120
        assert self.systemActiveError.targetSystemName == source.systemName
        assert self.systemActiveError.targetSystemMachine == source.systemMachine
        assert self.systemActiveError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemActiveError.set_target_from_system(badSource) == False
        assert self.systemActiveError.targetId == 55

        source._systemName = 123
        assert self.systemActiveError.set_target_from_system(source) == False

        self.systemActiveError.lock()
        assert self.systemActiveError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemActiveError.update({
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
        assert self.systemActiveError.stateName == "isActive"
        assert self.systemActiveError.oldState == "old"
        assert self.systemActiveError.newState == "new"
        assert self.systemActiveError.targetSystemName == "new-computer"
        assert self.systemActiveError.targetSystemMachine == "arm64"
        assert self.systemActiveError.targetSystemComponentCount == 5
        assert self.systemActiveError.targetId == 43
        assert self.systemActiveError.targetClassUuid == "new-target-uuid"
        assert self.systemActiveError.targetClassName == "NewTarget"
        assert self.systemActiveError.targetClassId == 11
        assert self.systemActiveError.targetClassCode == 257
        assert self.systemActiveError.description == "updated"

        assert self.systemActiveError.update({"unknownKey": 1}) == False
        assert self.systemActiveError.update("not_a_dict") == False
        assert self.systemActiveError.update({"readOnly": True}) == True
        assert self.systemActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemActiveError.to_dict()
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
        assert data["checksum"] == self.systemActiveError.checksum
        assert "checksum" not in self.systemActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemActiveError(readOnly=False)
        assert target.from_dict(self.systemActiveError.to_dict()) == True
        assert target == self.systemActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemActiveError)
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
        assert self.systemActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemActiveError.uuid == "restored-uuid"
        assert self.systemActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemActiveError.checksum
        assert self.systemActiveError.restore_identity({}) == False
        assert self.systemActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemActiveError.clone()
            assert clone.uuid != self.systemActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemActiveError = self.build_systemActiveError(readOnly=True)
        assert lockedSystemActiveError.unlock() == True
        assert lockedSystemActiveError.instanceVersion == 2
        assert lockedSystemActiveError.unlock() == False
        assert lockedSystemActiveError.instanceVersion == 2
