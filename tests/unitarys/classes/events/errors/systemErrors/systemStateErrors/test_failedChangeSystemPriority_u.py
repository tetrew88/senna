"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemPriority import *

class Test_failedChangeSystemPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeSystemPriority

            attribute:
                failedChangeSystemPriority: class to test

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

    def build_failedChangeSystemPriority(self, readOnly: bool = False):
        return FailedChangeSystemPriority(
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
            eventType="failedChangeSystemPriority",
            event="failed change system priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemPriority",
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
            self.failedChangeSystemPriority = self.build_failedChangeSystemPriority()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeSystemPriority, FailedChangeSystemPriority)
        assert isinstance(self.failedChangeSystemPriority, SystemStateError)
        assert isinstance(self.failedChangeSystemPriority, SystemError)
        assert isinstance(self.failedChangeSystemPriority, SystemEvent)
        assert isinstance(self.failedChangeSystemPriority, ClassStateError)
        assert isinstance(self.failedChangeSystemPriority, ClassStateEvent)
        assert isinstance(self.failedChangeSystemPriority, ClassError)
        assert isinstance(self.failedChangeSystemPriority, ClassEvent)
        assert isinstance(self.failedChangeSystemPriority, Error)
        assert isinstance(self.failedChangeSystemPriority, Event)
        assert isinstance(self.failedChangeSystemPriority, MainClass)
        assert isinstance(self.failedChangeSystemPriority, Exception)

        assert self.failedChangeSystemPriority.id == 1
        assert self.failedChangeSystemPriority.stateName == "readOnly"
        assert self.failedChangeSystemPriority.oldState == "False"
        assert self.failedChangeSystemPriority.newState == "True"
        assert self.failedChangeSystemPriority.targetSystemName == "office-computer"
        assert self.failedChangeSystemPriority.targetSystemMachine == "AMD64"
        assert self.failedChangeSystemPriority.targetSystemComponentCount == 4
        assert self.failedChangeSystemPriority.targetId == 42
        assert self.failedChangeSystemPriority.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeSystemPriority.targetClassName == "TestTarget"
        assert self.failedChangeSystemPriority.targetClassId == 10
        assert self.failedChangeSystemPriority.targetClassCode == 256
        assert self.failedChangeSystemPriority.eventType == "failedChangeSystemPriority"
        assert self.failedChangeSystemPriority.event == "failed change system priority"
        assert self.failedChangeSystemPriority.classType == "FailedChangeSystemPriority"
        assert self.failedChangeSystemPriority.className == "FailedChangeSystemPriority"
        assert self.failedChangeSystemPriority.isConform == True

    def test_creation(self):
        defaultFailedChangeSystemPriority = FailedChangeSystemPriority()
        assert defaultFailedChangeSystemPriority.id == 0
        assert defaultFailedChangeSystemPriority.readOnly == True
        assert defaultFailedChangeSystemPriority.stateName == "priority"
        assert defaultFailedChangeSystemPriority.oldState == "0"
        assert defaultFailedChangeSystemPriority.newState == "1"
        assert defaultFailedChangeSystemPriority.targetSystemName == ""
        assert defaultFailedChangeSystemPriority.targetSystemMachine == ""
        assert defaultFailedChangeSystemPriority.targetSystemComponentCount == 0
        assert defaultFailedChangeSystemPriority.targetId == 0
        assert defaultFailedChangeSystemPriority.targetClassUuid == ""
        assert defaultFailedChangeSystemPriority.targetClassName == ""
        assert defaultFailedChangeSystemPriority.targetClassId == 0
        assert defaultFailedChangeSystemPriority.targetClassCode == 0
        assert defaultFailedChangeSystemPriority.eventType == "systemStateError"
        assert defaultFailedChangeSystemPriority.event == "failed change system priority"
        assert defaultFailedChangeSystemPriority.eventCode == 500
        assert defaultFailedChangeSystemPriority.eventLevel == 2
        assert defaultFailedChangeSystemPriority.classType == "FailedChangeSystemPriority"
        assert defaultFailedChangeSystemPriority.className == "FailedChangeSystemPriority"
        assert defaultFailedChangeSystemPriority.isConform == True

        with self.assertRaises(FailedChangeSystemPriority):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(SystemStateError):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(SystemError):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(SystemEvent):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(ClassError):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(Error):
            raise defaultFailedChangeSystemPriority
        with self.assertRaises(Event):
            raise defaultFailedChangeSystemPriority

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
                FailedChangeSystemPriority(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeSystemPriority.to_dict()
        createdFailedChangeSystemPriority = FailedChangeSystemPriority.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeSystemPriority, FailedChangeSystemPriority)
        assert createdFailedChangeSystemPriority == self.failedChangeSystemPriority
        assert createdFailedChangeSystemPriority.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeSystemPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemPriority.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeSystemPriority = FailedChangeSystemPriority.__init_from_json__(self.failedChangeSystemPriority.to_json())
        assert isinstance(createdFailedChangeSystemPriority, FailedChangeSystemPriority)
        assert createdFailedChangeSystemPriority == self.failedChangeSystemPriority

        with self.assertRaises(TypeError):
            FailedChangeSystemPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemPriority.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeSystemPriority = FailedChangeSystemPriority.__init_from_bytes__(self.failedChangeSystemPriority.to_bytes())
        assert isinstance(createdFailedChangeSystemPriority, FailedChangeSystemPriority)
        assert createdFailedChangeSystemPriority == self.failedChangeSystemPriority

        with self.assertRaises(TypeError):
            FailedChangeSystemPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemPriority.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeSystemPriority, attributeName, newValue)
            assert getattr(self.failedChangeSystemPriority, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeSystemPriority, attributeName, badValue)
            assert getattr(self.failedChangeSystemPriority, attributeName) == newValue

            self.failedChangeSystemPriority.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemPriority, attributeName, newValue)
            self.failedChangeSystemPriority.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeSystemPriority.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeSystemPriority, attributeName)
            setattr(self.failedChangeSystemPriority, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeSystemPriority, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeSystemPriority.check_attributes_conformity() == False
            assert self.failedChangeSystemPriority.isConform == False
            assert str(self.failedChangeSystemPriority) == NOT_CONFORM_TEXT

            setattr(self.failedChangeSystemPriority, f"_{attributeName}", value)
            assert getattr(self.failedChangeSystemPriority, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeSystemPriority.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeSystemPriority.set_target_from_instance(source) == True
        assert self.failedChangeSystemPriority.targetId == 55
        assert self.failedChangeSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemPriority.targetClassName == source.className
        assert self.failedChangeSystemPriority.targetClassId == 12
        assert self.failedChangeSystemPriority.targetClassCode == 0x120
        assert self.failedChangeSystemPriority.targetSystemName == source.systemName
        assert self.failedChangeSystemPriority.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemPriority.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedChangeSystemPriority.set_target_from_instance(badSource) == False
        assert self.failedChangeSystemPriority.targetId == 55

        source._systemName = 123
        assert self.failedChangeSystemPriority.set_target_from_instance(source) == False

        self.failedChangeSystemPriority.lock()
        assert self.failedChangeSystemPriority.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedChangeSystemPriority.set_target_from_system(source) == True
        assert self.failedChangeSystemPriority.targetId == 55
        assert self.failedChangeSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemPriority.targetClassName == source.className
        assert self.failedChangeSystemPriority.targetClassId == 12
        assert self.failedChangeSystemPriority.targetClassCode == 0x120
        assert self.failedChangeSystemPriority.targetSystemName == source.systemName
        assert self.failedChangeSystemPriority.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemPriority.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedChangeSystemPriority.set_target_from_system(badSource) == False
        assert self.failedChangeSystemPriority.targetId == 55

        source._systemName = 123
        assert self.failedChangeSystemPriority.set_target_from_system(source) == False

        self.failedChangeSystemPriority.lock()
        assert self.failedChangeSystemPriority.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeSystemPriority.update({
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
        assert self.failedChangeSystemPriority.stateName == "isActive"
        assert self.failedChangeSystemPriority.oldState == "old"
        assert self.failedChangeSystemPriority.newState == "new"
        assert self.failedChangeSystemPriority.targetSystemName == "new-computer"
        assert self.failedChangeSystemPriority.targetSystemMachine == "arm64"
        assert self.failedChangeSystemPriority.targetSystemComponentCount == 5
        assert self.failedChangeSystemPriority.targetId == 43
        assert self.failedChangeSystemPriority.targetClassUuid == "new-target-uuid"
        assert self.failedChangeSystemPriority.targetClassName == "NewTarget"
        assert self.failedChangeSystemPriority.targetClassId == 11
        assert self.failedChangeSystemPriority.targetClassCode == 257
        assert self.failedChangeSystemPriority.description == "updated"

        assert self.failedChangeSystemPriority.update({"unknownKey": 1}) == False
        assert self.failedChangeSystemPriority.update("not_a_dict") == False
        assert self.failedChangeSystemPriority.update({"readOnly": True}) == True
        assert self.failedChangeSystemPriority.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeSystemPriority.to_dict()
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
        assert data["checksum"] == self.failedChangeSystemPriority.checksum
        assert "checksum" not in self.failedChangeSystemPriority.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeSystemPriority(readOnly=False)
        assert target.from_dict(self.failedChangeSystemPriority.to_dict()) == True
        assert target == self.failedChangeSystemPriority

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeSystemPriority.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeSystemPriority.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeSystemPriority)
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
        assert self.failedChangeSystemPriority.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeSystemPriority.uuid == "restored-uuid"
        assert self.failedChangeSystemPriority.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeSystemPriority.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeSystemPriority.checksum
        assert self.failedChangeSystemPriority.restore_identity({}) == False
        assert self.failedChangeSystemPriority.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeSystemPriority.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeSystemPriority.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeSystemPriority.clone()
            assert clone.uuid != self.failedChangeSystemPriority.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeSystemPriority.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeSystemPriority = self.build_failedChangeSystemPriority(readOnly=True)
        assert lockedFailedChangeSystemPriority.unlock() == True
        assert lockedFailedChangeSystemPriority.instanceVersion == 2
        assert lockedFailedChangeSystemPriority.unlock() == False
        assert lockedFailedChangeSystemPriority.instanceVersion == 2
