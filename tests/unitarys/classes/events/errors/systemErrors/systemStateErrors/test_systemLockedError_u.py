"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemLockedError import *

class Test_systemLockedError_u(unittest.TestCase):
    """
        testing class of the SystemLockedError

            attribute:
                systemLockedError: class to test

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

    def build_systemLockedError(self, readOnly: bool = False):
        return SystemLockedError(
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
            eventType="systemLockedError",
            event="system locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLockedError",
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
            self.systemLockedError = self.build_systemLockedError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemLockedError, SystemLockedError)
        assert isinstance(self.systemLockedError, SystemStateError)
        assert isinstance(self.systemLockedError, SystemError)
        assert isinstance(self.systemLockedError, SystemEvent)
        assert isinstance(self.systemLockedError, ClassStateError)
        assert isinstance(self.systemLockedError, ClassStateEvent)
        assert isinstance(self.systemLockedError, ClassError)
        assert isinstance(self.systemLockedError, ClassEvent)
        assert isinstance(self.systemLockedError, Error)
        assert isinstance(self.systemLockedError, Event)
        assert isinstance(self.systemLockedError, MainClass)
        assert isinstance(self.systemLockedError, Exception)

        assert self.systemLockedError.id == 1
        assert self.systemLockedError.stateName == "readOnly"
        assert self.systemLockedError.oldState == "False"
        assert self.systemLockedError.newState == "True"
        assert self.systemLockedError.targetSystemName == "office-computer"
        assert self.systemLockedError.targetSystemMachine == "AMD64"
        assert self.systemLockedError.targetSystemComponentCount == 4
        assert self.systemLockedError.targetId == 42
        assert self.systemLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemLockedError.targetClassName == "TestTarget"
        assert self.systemLockedError.targetClassId == 10
        assert self.systemLockedError.targetClassCode == 256
        assert self.systemLockedError.eventType == "systemLockedError"
        assert self.systemLockedError.event == "system locked error"
        assert self.systemLockedError.classType == "SystemLockedError"
        assert self.systemLockedError.className == "SystemLockedError"
        assert self.systemLockedError.isConform == True

    def test_creation(self):
        defaultSystemLockedError = SystemLockedError()
        assert defaultSystemLockedError.id == 0
        assert defaultSystemLockedError.readOnly == True
        assert defaultSystemLockedError.stateName == "readOnly"
        assert defaultSystemLockedError.oldState == "True"
        assert defaultSystemLockedError.newState == "False"
        assert defaultSystemLockedError.targetSystemName == ""
        assert defaultSystemLockedError.targetSystemMachine == ""
        assert defaultSystemLockedError.targetSystemComponentCount == 0
        assert defaultSystemLockedError.targetId == 0
        assert defaultSystemLockedError.targetClassUuid == ""
        assert defaultSystemLockedError.targetClassName == ""
        assert defaultSystemLockedError.targetClassId == 0
        assert defaultSystemLockedError.targetClassCode == 0
        assert defaultSystemLockedError.eventType == "systemStateError"
        assert defaultSystemLockedError.event == "system locked error"
        assert defaultSystemLockedError.eventCode == 423
        assert defaultSystemLockedError.eventLevel == 2
        assert defaultSystemLockedError.classType == "SystemLockedError"
        assert defaultSystemLockedError.className == "SystemLockedError"
        assert defaultSystemLockedError.isConform == True

        with self.assertRaises(SystemLockedError):
            raise defaultSystemLockedError
        with self.assertRaises(SystemStateError):
            raise defaultSystemLockedError
        with self.assertRaises(SystemError):
            raise defaultSystemLockedError
        with self.assertRaises(SystemEvent):
            raise defaultSystemLockedError
        with self.assertRaises(ClassStateError):
            raise defaultSystemLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemLockedError
        with self.assertRaises(ClassError):
            raise defaultSystemLockedError
        with self.assertRaises(ClassEvent):
            raise defaultSystemLockedError
        with self.assertRaises(Error):
            raise defaultSystemLockedError
        with self.assertRaises(Event):
            raise defaultSystemLockedError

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
                SystemLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemLockedError.to_dict()
        createdSystemLockedError = SystemLockedError.__init_from_dict__(validDict)
        assert isinstance(createdSystemLockedError, SystemLockedError)
        assert createdSystemLockedError == self.systemLockedError
        assert createdSystemLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemLockedError = SystemLockedError.__init_from_json__(self.systemLockedError.to_json())
        assert isinstance(createdSystemLockedError, SystemLockedError)
        assert createdSystemLockedError == self.systemLockedError

        with self.assertRaises(TypeError):
            SystemLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemLockedError = SystemLockedError.__init_from_bytes__(self.systemLockedError.to_bytes())
        assert isinstance(createdSystemLockedError, SystemLockedError)
        assert createdSystemLockedError == self.systemLockedError

        with self.assertRaises(TypeError):
            SystemLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemLockedError, attributeName, newValue)
            assert getattr(self.systemLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemLockedError, attributeName, badValue)
            assert getattr(self.systemLockedError, attributeName) == newValue

            self.systemLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemLockedError, attributeName, newValue)
            self.systemLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemLockedError.check_attributes_conformity() == True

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
            value = getattr(self.systemLockedError, attributeName)
            setattr(self.systemLockedError, f"_{attributeName}", badValue)
            assert getattr(self.systemLockedError, f"check_{attributeName}_conformity")() == False
            assert self.systemLockedError.check_attributes_conformity() == False
            assert self.systemLockedError.isConform == False
            assert str(self.systemLockedError) == NOT_CONFORM_TEXT

            setattr(self.systemLockedError, f"_{attributeName}", value)
            assert getattr(self.systemLockedError, f"check_{attributeName}_conformity")() == True
            assert self.systemLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemLockedError.set_target_from_instance(source) == True
        assert self.systemLockedError.targetId == 55
        assert self.systemLockedError.targetClassUuid == source.uuid
        assert self.systemLockedError.targetClassName == source.className
        assert self.systemLockedError.targetClassId == 12
        assert self.systemLockedError.targetClassCode == 0x120
        assert self.systemLockedError.targetSystemName == source.systemName
        assert self.systemLockedError.targetSystemMachine == source.systemMachine
        assert self.systemLockedError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLockedError.set_target_from_instance(badSource) == False
        assert self.systemLockedError.targetId == 55

        source._systemName = 123
        assert self.systemLockedError.set_target_from_instance(source) == False

        self.systemLockedError.lock()
        assert self.systemLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemLockedError.set_target_from_system(source) == True
        assert self.systemLockedError.targetId == 55
        assert self.systemLockedError.targetClassUuid == source.uuid
        assert self.systemLockedError.targetClassName == source.className
        assert self.systemLockedError.targetClassId == 12
        assert self.systemLockedError.targetClassCode == 0x120
        assert self.systemLockedError.targetSystemName == source.systemName
        assert self.systemLockedError.targetSystemMachine == source.systemMachine
        assert self.systemLockedError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLockedError.set_target_from_system(badSource) == False
        assert self.systemLockedError.targetId == 55

        source._systemName = 123
        assert self.systemLockedError.set_target_from_system(source) == False

        self.systemLockedError.lock()
        assert self.systemLockedError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemLockedError.update({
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
        assert self.systemLockedError.stateName == "isActive"
        assert self.systemLockedError.oldState == "old"
        assert self.systemLockedError.newState == "new"
        assert self.systemLockedError.targetSystemName == "new-computer"
        assert self.systemLockedError.targetSystemMachine == "arm64"
        assert self.systemLockedError.targetSystemComponentCount == 5
        assert self.systemLockedError.targetId == 43
        assert self.systemLockedError.targetClassUuid == "new-target-uuid"
        assert self.systemLockedError.targetClassName == "NewTarget"
        assert self.systemLockedError.targetClassId == 11
        assert self.systemLockedError.targetClassCode == 257
        assert self.systemLockedError.description == "updated"

        assert self.systemLockedError.update({"unknownKey": 1}) == False
        assert self.systemLockedError.update("not_a_dict") == False
        assert self.systemLockedError.update({"readOnly": True}) == True
        assert self.systemLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemLockedError.to_dict()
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
        assert data["checksum"] == self.systemLockedError.checksum
        assert "checksum" not in self.systemLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemLockedError(readOnly=False)
        assert target.from_dict(self.systemLockedError.to_dict()) == True
        assert target == self.systemLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemLockedError)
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
        assert self.systemLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemLockedError.uuid == "restored-uuid"
        assert self.systemLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemLockedError.checksum
        assert self.systemLockedError.restore_identity({}) == False
        assert self.systemLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemLockedError.clone()
            assert clone.uuid != self.systemLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemLockedError = self.build_systemLockedError(readOnly=True)
        assert lockedSystemLockedError.unlock() == True
        assert lockedSystemLockedError.instanceVersion == 2
        assert lockedSystemLockedError.unlock() == False
        assert lockedSystemLockedError.instanceVersion == 2
