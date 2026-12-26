"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemPriorityError import *

class Test_systemPriorityError_u(unittest.TestCase):
    """
        testing class of the SystemPriorityError

            attribute:
                systemPriorityError: class to test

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

    def build_systemPriorityError(self, readOnly: bool = False):
        return SystemPriorityError(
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
            eventType="systemPriorityError",
            event="system priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemPriorityError",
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
            self.systemPriorityError = self.build_systemPriorityError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemPriorityError, SystemPriorityError)
        assert isinstance(self.systemPriorityError, SystemStateError)
        assert isinstance(self.systemPriorityError, SystemError)
        assert isinstance(self.systemPriorityError, SystemEvent)
        assert isinstance(self.systemPriorityError, ClassStateError)
        assert isinstance(self.systemPriorityError, ClassStateEvent)
        assert isinstance(self.systemPriorityError, ClassError)
        assert isinstance(self.systemPriorityError, ClassEvent)
        assert isinstance(self.systemPriorityError, Error)
        assert isinstance(self.systemPriorityError, Event)
        assert isinstance(self.systemPriorityError, MainClass)
        assert isinstance(self.systemPriorityError, Exception)

        assert self.systemPriorityError.id == 1
        assert self.systemPriorityError.stateName == "readOnly"
        assert self.systemPriorityError.oldState == "False"
        assert self.systemPriorityError.newState == "True"
        assert self.systemPriorityError.targetSystemName == "office-computer"
        assert self.systemPriorityError.targetSystemMachine == "AMD64"
        assert self.systemPriorityError.targetSystemComponentCount == 4
        assert self.systemPriorityError.targetId == 42
        assert self.systemPriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemPriorityError.targetClassName == "TestTarget"
        assert self.systemPriorityError.targetClassId == 10
        assert self.systemPriorityError.targetClassCode == 256
        assert self.systemPriorityError.eventType == "systemPriorityError"
        assert self.systemPriorityError.event == "system priority error"
        assert self.systemPriorityError.classType == "SystemPriorityError"
        assert self.systemPriorityError.className == "SystemPriorityError"
        assert self.systemPriorityError.isConform == True

    def test_creation(self):
        defaultSystemPriorityError = SystemPriorityError()
        assert defaultSystemPriorityError.id == 0
        assert defaultSystemPriorityError.readOnly == True
        assert defaultSystemPriorityError.stateName == "priority"
        assert defaultSystemPriorityError.oldState == "0"
        assert defaultSystemPriorityError.newState == "3"
        assert defaultSystemPriorityError.targetSystemName == ""
        assert defaultSystemPriorityError.targetSystemMachine == ""
        assert defaultSystemPriorityError.targetSystemComponentCount == 0
        assert defaultSystemPriorityError.targetId == 0
        assert defaultSystemPriorityError.targetClassUuid == ""
        assert defaultSystemPriorityError.targetClassName == ""
        assert defaultSystemPriorityError.targetClassId == 0
        assert defaultSystemPriorityError.targetClassCode == 0
        assert defaultSystemPriorityError.eventType == "systemStateError"
        assert defaultSystemPriorityError.event == "system priority error"
        assert defaultSystemPriorityError.eventCode == 403
        assert defaultSystemPriorityError.eventLevel == 2
        assert defaultSystemPriorityError.classType == "SystemPriorityError"
        assert defaultSystemPriorityError.className == "SystemPriorityError"
        assert defaultSystemPriorityError.isConform == True

        with self.assertRaises(SystemPriorityError):
            raise defaultSystemPriorityError
        with self.assertRaises(SystemStateError):
            raise defaultSystemPriorityError
        with self.assertRaises(SystemError):
            raise defaultSystemPriorityError
        with self.assertRaises(SystemEvent):
            raise defaultSystemPriorityError
        with self.assertRaises(ClassStateError):
            raise defaultSystemPriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemPriorityError
        with self.assertRaises(ClassError):
            raise defaultSystemPriorityError
        with self.assertRaises(ClassEvent):
            raise defaultSystemPriorityError
        with self.assertRaises(Error):
            raise defaultSystemPriorityError
        with self.assertRaises(Event):
            raise defaultSystemPriorityError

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
                SystemPriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemPriorityError.to_dict()
        createdSystemPriorityError = SystemPriorityError.__init_from_dict__(validDict)
        assert isinstance(createdSystemPriorityError, SystemPriorityError)
        assert createdSystemPriorityError == self.systemPriorityError
        assert createdSystemPriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemPriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemPriorityError = SystemPriorityError.__init_from_json__(self.systemPriorityError.to_json())
        assert isinstance(createdSystemPriorityError, SystemPriorityError)
        assert createdSystemPriorityError == self.systemPriorityError

        with self.assertRaises(TypeError):
            SystemPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemPriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemPriorityError = SystemPriorityError.__init_from_bytes__(self.systemPriorityError.to_bytes())
        assert isinstance(createdSystemPriorityError, SystemPriorityError)
        assert createdSystemPriorityError == self.systemPriorityError

        with self.assertRaises(TypeError):
            SystemPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemPriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemPriorityError, attributeName, newValue)
            assert getattr(self.systemPriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemPriorityError, attributeName, badValue)
            assert getattr(self.systemPriorityError, attributeName) == newValue

            self.systemPriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemPriorityError, attributeName, newValue)
            self.systemPriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemPriorityError.check_attributes_conformity() == True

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
            value = getattr(self.systemPriorityError, attributeName)
            setattr(self.systemPriorityError, f"_{attributeName}", badValue)
            assert getattr(self.systemPriorityError, f"check_{attributeName}_conformity")() == False
            assert self.systemPriorityError.check_attributes_conformity() == False
            assert self.systemPriorityError.isConform == False
            assert str(self.systemPriorityError) == NOT_CONFORM_TEXT

            setattr(self.systemPriorityError, f"_{attributeName}", value)
            assert getattr(self.systemPriorityError, f"check_{attributeName}_conformity")() == True
            assert self.systemPriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemPriorityError.set_target_from_instance(source) == True
        assert self.systemPriorityError.targetId == 55
        assert self.systemPriorityError.targetClassUuid == source.uuid
        assert self.systemPriorityError.targetClassName == source.className
        assert self.systemPriorityError.targetClassId == 12
        assert self.systemPriorityError.targetClassCode == 0x120
        assert self.systemPriorityError.targetSystemName == source.systemName
        assert self.systemPriorityError.targetSystemMachine == source.systemMachine
        assert self.systemPriorityError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemPriorityError.set_target_from_instance(badSource) == False
        assert self.systemPriorityError.targetId == 55

        source._systemName = 123
        assert self.systemPriorityError.set_target_from_instance(source) == False

        self.systemPriorityError.lock()
        assert self.systemPriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemPriorityError.set_target_from_system(source) == True
        assert self.systemPriorityError.targetId == 55
        assert self.systemPriorityError.targetClassUuid == source.uuid
        assert self.systemPriorityError.targetClassName == source.className
        assert self.systemPriorityError.targetClassId == 12
        assert self.systemPriorityError.targetClassCode == 0x120
        assert self.systemPriorityError.targetSystemName == source.systemName
        assert self.systemPriorityError.targetSystemMachine == source.systemMachine
        assert self.systemPriorityError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemPriorityError.set_target_from_system(badSource) == False
        assert self.systemPriorityError.targetId == 55

        source._systemName = 123
        assert self.systemPriorityError.set_target_from_system(source) == False

        self.systemPriorityError.lock()
        assert self.systemPriorityError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemPriorityError.update({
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
        assert self.systemPriorityError.stateName == "isActive"
        assert self.systemPriorityError.oldState == "old"
        assert self.systemPriorityError.newState == "new"
        assert self.systemPriorityError.targetSystemName == "new-computer"
        assert self.systemPriorityError.targetSystemMachine == "arm64"
        assert self.systemPriorityError.targetSystemComponentCount == 5
        assert self.systemPriorityError.targetId == 43
        assert self.systemPriorityError.targetClassUuid == "new-target-uuid"
        assert self.systemPriorityError.targetClassName == "NewTarget"
        assert self.systemPriorityError.targetClassId == 11
        assert self.systemPriorityError.targetClassCode == 257
        assert self.systemPriorityError.description == "updated"

        assert self.systemPriorityError.update({"unknownKey": 1}) == False
        assert self.systemPriorityError.update("not_a_dict") == False
        assert self.systemPriorityError.update({"readOnly": True}) == True
        assert self.systemPriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemPriorityError.to_dict()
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
        assert data["checksum"] == self.systemPriorityError.checksum
        assert "checksum" not in self.systemPriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemPriorityError(readOnly=False)
        assert target.from_dict(self.systemPriorityError.to_dict()) == True
        assert target == self.systemPriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemPriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemPriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemPriorityError)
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
        assert self.systemPriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemPriorityError.uuid == "restored-uuid"
        assert self.systemPriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemPriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemPriorityError.checksum
        assert self.systemPriorityError.restore_identity({}) == False
        assert self.systemPriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemPriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemPriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemPriorityError.clone()
            assert clone.uuid != self.systemPriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemPriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemPriorityError = self.build_systemPriorityError(readOnly=True)
        assert lockedSystemPriorityError.unlock() == True
        assert lockedSystemPriorityError.instanceVersion == 2
        assert lockedSystemPriorityError.unlock() == False
        assert lockedSystemPriorityError.instanceVersion == 2
