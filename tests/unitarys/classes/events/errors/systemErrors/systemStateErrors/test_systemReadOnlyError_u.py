"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemReadOnlyError import *

class Test_systemReadOnlyError_u(unittest.TestCase):
    """
        testing class of the SystemReadOnlyError

            attribute:
                systemReadOnlyError: class to test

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

    def build_systemReadOnlyError(self, readOnly: bool = False):
        return SystemReadOnlyError(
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
            eventType="systemReadOnlyError",
            event="system read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemReadOnlyError",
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
            self.systemReadOnlyError = self.build_systemReadOnlyError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemReadOnlyError, SystemReadOnlyError)
        assert isinstance(self.systemReadOnlyError, SystemStateError)
        assert isinstance(self.systemReadOnlyError, SystemError)
        assert isinstance(self.systemReadOnlyError, SystemEvent)
        assert isinstance(self.systemReadOnlyError, ClassStateError)
        assert isinstance(self.systemReadOnlyError, ClassStateEvent)
        assert isinstance(self.systemReadOnlyError, ClassError)
        assert isinstance(self.systemReadOnlyError, ClassEvent)
        assert isinstance(self.systemReadOnlyError, Error)
        assert isinstance(self.systemReadOnlyError, Event)
        assert isinstance(self.systemReadOnlyError, MainClass)
        assert isinstance(self.systemReadOnlyError, Exception)

        assert self.systemReadOnlyError.id == 1
        assert self.systemReadOnlyError.stateName == "readOnly"
        assert self.systemReadOnlyError.oldState == "False"
        assert self.systemReadOnlyError.newState == "True"
        assert self.systemReadOnlyError.targetSystemName == "office-computer"
        assert self.systemReadOnlyError.targetSystemMachine == "AMD64"
        assert self.systemReadOnlyError.targetSystemComponentCount == 4
        assert self.systemReadOnlyError.targetId == 42
        assert self.systemReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemReadOnlyError.targetClassName == "TestTarget"
        assert self.systemReadOnlyError.targetClassId == 10
        assert self.systemReadOnlyError.targetClassCode == 256
        assert self.systemReadOnlyError.eventType == "systemReadOnlyError"
        assert self.systemReadOnlyError.event == "system read only error"
        assert self.systemReadOnlyError.classType == "SystemReadOnlyError"
        assert self.systemReadOnlyError.className == "SystemReadOnlyError"
        assert self.systemReadOnlyError.isConform == True

    def test_creation(self):
        defaultSystemReadOnlyError = SystemReadOnlyError()
        assert defaultSystemReadOnlyError.id == 0
        assert defaultSystemReadOnlyError.readOnly == True
        assert defaultSystemReadOnlyError.stateName == "readOnly"
        assert defaultSystemReadOnlyError.oldState == "True"
        assert defaultSystemReadOnlyError.newState == "False"
        assert defaultSystemReadOnlyError.targetSystemName == ""
        assert defaultSystemReadOnlyError.targetSystemMachine == ""
        assert defaultSystemReadOnlyError.targetSystemComponentCount == 0
        assert defaultSystemReadOnlyError.targetId == 0
        assert defaultSystemReadOnlyError.targetClassUuid == ""
        assert defaultSystemReadOnlyError.targetClassName == ""
        assert defaultSystemReadOnlyError.targetClassId == 0
        assert defaultSystemReadOnlyError.targetClassCode == 0
        assert defaultSystemReadOnlyError.eventType == "systemStateError"
        assert defaultSystemReadOnlyError.event == "system read only error"
        assert defaultSystemReadOnlyError.eventCode == 403
        assert defaultSystemReadOnlyError.eventLevel == 2
        assert defaultSystemReadOnlyError.classType == "SystemReadOnlyError"
        assert defaultSystemReadOnlyError.className == "SystemReadOnlyError"
        assert defaultSystemReadOnlyError.isConform == True

        with self.assertRaises(SystemReadOnlyError):
            raise defaultSystemReadOnlyError
        with self.assertRaises(SystemStateError):
            raise defaultSystemReadOnlyError
        with self.assertRaises(SystemError):
            raise defaultSystemReadOnlyError
        with self.assertRaises(SystemEvent):
            raise defaultSystemReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultSystemReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultSystemReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultSystemReadOnlyError
        with self.assertRaises(Error):
            raise defaultSystemReadOnlyError
        with self.assertRaises(Event):
            raise defaultSystemReadOnlyError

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
                SystemReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemReadOnlyError.to_dict()
        createdSystemReadOnlyError = SystemReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdSystemReadOnlyError, SystemReadOnlyError)
        assert createdSystemReadOnlyError == self.systemReadOnlyError
        assert createdSystemReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemReadOnlyError = SystemReadOnlyError.__init_from_json__(self.systemReadOnlyError.to_json())
        assert isinstance(createdSystemReadOnlyError, SystemReadOnlyError)
        assert createdSystemReadOnlyError == self.systemReadOnlyError

        with self.assertRaises(TypeError):
            SystemReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemReadOnlyError = SystemReadOnlyError.__init_from_bytes__(self.systemReadOnlyError.to_bytes())
        assert isinstance(createdSystemReadOnlyError, SystemReadOnlyError)
        assert createdSystemReadOnlyError == self.systemReadOnlyError

        with self.assertRaises(TypeError):
            SystemReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemReadOnlyError, attributeName, newValue)
            assert getattr(self.systemReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemReadOnlyError, attributeName, badValue)
            assert getattr(self.systemReadOnlyError, attributeName) == newValue

            self.systemReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemReadOnlyError, attributeName, newValue)
            self.systemReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.systemReadOnlyError, attributeName)
            setattr(self.systemReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.systemReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.systemReadOnlyError.check_attributes_conformity() == False
            assert self.systemReadOnlyError.isConform == False
            assert str(self.systemReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.systemReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.systemReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.systemReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemReadOnlyError.set_target_from_instance(source) == True
        assert self.systemReadOnlyError.targetId == 55
        assert self.systemReadOnlyError.targetClassUuid == source.uuid
        assert self.systemReadOnlyError.targetClassName == source.className
        assert self.systemReadOnlyError.targetClassId == 12
        assert self.systemReadOnlyError.targetClassCode == 0x120
        assert self.systemReadOnlyError.targetSystemName == source.systemName
        assert self.systemReadOnlyError.targetSystemMachine == source.systemMachine
        assert self.systemReadOnlyError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemReadOnlyError.set_target_from_instance(badSource) == False
        assert self.systemReadOnlyError.targetId == 55

        source._systemName = 123
        assert self.systemReadOnlyError.set_target_from_instance(source) == False

        self.systemReadOnlyError.lock()
        assert self.systemReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemReadOnlyError.set_target_from_system(source) == True
        assert self.systemReadOnlyError.targetId == 55
        assert self.systemReadOnlyError.targetClassUuid == source.uuid
        assert self.systemReadOnlyError.targetClassName == source.className
        assert self.systemReadOnlyError.targetClassId == 12
        assert self.systemReadOnlyError.targetClassCode == 0x120
        assert self.systemReadOnlyError.targetSystemName == source.systemName
        assert self.systemReadOnlyError.targetSystemMachine == source.systemMachine
        assert self.systemReadOnlyError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemReadOnlyError.set_target_from_system(badSource) == False
        assert self.systemReadOnlyError.targetId == 55

        source._systemName = 123
        assert self.systemReadOnlyError.set_target_from_system(source) == False

        self.systemReadOnlyError.lock()
        assert self.systemReadOnlyError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemReadOnlyError.update({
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
        assert self.systemReadOnlyError.stateName == "isActive"
        assert self.systemReadOnlyError.oldState == "old"
        assert self.systemReadOnlyError.newState == "new"
        assert self.systemReadOnlyError.targetSystemName == "new-computer"
        assert self.systemReadOnlyError.targetSystemMachine == "arm64"
        assert self.systemReadOnlyError.targetSystemComponentCount == 5
        assert self.systemReadOnlyError.targetId == 43
        assert self.systemReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.systemReadOnlyError.targetClassName == "NewTarget"
        assert self.systemReadOnlyError.targetClassId == 11
        assert self.systemReadOnlyError.targetClassCode == 257
        assert self.systemReadOnlyError.description == "updated"

        assert self.systemReadOnlyError.update({"unknownKey": 1}) == False
        assert self.systemReadOnlyError.update("not_a_dict") == False
        assert self.systemReadOnlyError.update({"readOnly": True}) == True
        assert self.systemReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemReadOnlyError.to_dict()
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
        assert data["checksum"] == self.systemReadOnlyError.checksum
        assert "checksum" not in self.systemReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemReadOnlyError(readOnly=False)
        assert target.from_dict(self.systemReadOnlyError.to_dict()) == True
        assert target == self.systemReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemReadOnlyError)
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
        assert self.systemReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemReadOnlyError.uuid == "restored-uuid"
        assert self.systemReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemReadOnlyError.checksum
        assert self.systemReadOnlyError.restore_identity({}) == False
        assert self.systemReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemReadOnlyError.clone()
            assert clone.uuid != self.systemReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemReadOnlyError = self.build_systemReadOnlyError(readOnly=True)
        assert lockedSystemReadOnlyError.unlock() == True
        assert lockedSystemReadOnlyError.instanceVersion == 2
        assert lockedSystemReadOnlyError.unlock() == False
        assert lockedSystemReadOnlyError.instanceVersion == 2
