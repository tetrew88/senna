"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedCheckSystemConformity import *

class Test_failedCheckSystemConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemConformity

            attribute:
                failedCheckSystemConformity: class to test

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

    def build_failedCheckSystemConformity(self, readOnly: bool = False):
        return FailedCheckSystemConformity(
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
            eventType="failedCheckSystemConformity",
            event="failed check system conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemConformity",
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
            self.failedCheckSystemConformity = self.build_failedCheckSystemConformity()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemConformity, FailedCheckSystemConformity)
        assert isinstance(self.failedCheckSystemConformity, SystemStateError)
        assert isinstance(self.failedCheckSystemConformity, SystemError)
        assert isinstance(self.failedCheckSystemConformity, SystemEvent)
        assert isinstance(self.failedCheckSystemConformity, ClassStateError)
        assert isinstance(self.failedCheckSystemConformity, ClassStateEvent)
        assert isinstance(self.failedCheckSystemConformity, ClassError)
        assert isinstance(self.failedCheckSystemConformity, ClassEvent)
        assert isinstance(self.failedCheckSystemConformity, Error)
        assert isinstance(self.failedCheckSystemConformity, Event)
        assert isinstance(self.failedCheckSystemConformity, MainClass)
        assert isinstance(self.failedCheckSystemConformity, Exception)

        assert self.failedCheckSystemConformity.id == 1
        assert self.failedCheckSystemConformity.stateName == "readOnly"
        assert self.failedCheckSystemConformity.oldState == "False"
        assert self.failedCheckSystemConformity.newState == "True"
        assert self.failedCheckSystemConformity.targetSystemName == "office-computer"
        assert self.failedCheckSystemConformity.targetSystemMachine == "AMD64"
        assert self.failedCheckSystemConformity.targetSystemComponentCount == 4
        assert self.failedCheckSystemConformity.targetId == 42
        assert self.failedCheckSystemConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemConformity.targetClassName == "TestTarget"
        assert self.failedCheckSystemConformity.targetClassId == 10
        assert self.failedCheckSystemConformity.targetClassCode == 256
        assert self.failedCheckSystemConformity.eventType == "failedCheckSystemConformity"
        assert self.failedCheckSystemConformity.event == "failed check system conformity"
        assert self.failedCheckSystemConformity.classType == "FailedCheckSystemConformity"
        assert self.failedCheckSystemConformity.className == "FailedCheckSystemConformity"
        assert self.failedCheckSystemConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemConformity = FailedCheckSystemConformity()
        assert defaultFailedCheckSystemConformity.id == 0
        assert defaultFailedCheckSystemConformity.readOnly == True
        assert defaultFailedCheckSystemConformity.stateName == "isConform"
        assert defaultFailedCheckSystemConformity.oldState == "False"
        assert defaultFailedCheckSystemConformity.newState == "True"
        assert defaultFailedCheckSystemConformity.targetSystemName == ""
        assert defaultFailedCheckSystemConformity.targetSystemMachine == ""
        assert defaultFailedCheckSystemConformity.targetSystemComponentCount == 0
        assert defaultFailedCheckSystemConformity.targetId == 0
        assert defaultFailedCheckSystemConformity.targetClassUuid == ""
        assert defaultFailedCheckSystemConformity.targetClassName == ""
        assert defaultFailedCheckSystemConformity.targetClassId == 0
        assert defaultFailedCheckSystemConformity.targetClassCode == 0
        assert defaultFailedCheckSystemConformity.eventType == "systemStateError"
        assert defaultFailedCheckSystemConformity.event == "failed check system conformity"
        assert defaultFailedCheckSystemConformity.eventCode == 500
        assert defaultFailedCheckSystemConformity.eventLevel == 2
        assert defaultFailedCheckSystemConformity.classType == "FailedCheckSystemConformity"
        assert defaultFailedCheckSystemConformity.className == "FailedCheckSystemConformity"
        assert defaultFailedCheckSystemConformity.isConform == True

        with self.assertRaises(FailedCheckSystemConformity):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(SystemStateError):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(SystemError):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(SystemEvent):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemConformity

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
                FailedCheckSystemConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemConformity.to_dict()
        createdFailedCheckSystemConformity = FailedCheckSystemConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemConformity, FailedCheckSystemConformity)
        assert createdFailedCheckSystemConformity == self.failedCheckSystemConformity
        assert createdFailedCheckSystemConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemConformity = FailedCheckSystemConformity.__init_from_json__(self.failedCheckSystemConformity.to_json())
        assert isinstance(createdFailedCheckSystemConformity, FailedCheckSystemConformity)
        assert createdFailedCheckSystemConformity == self.failedCheckSystemConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemConformity = FailedCheckSystemConformity.__init_from_bytes__(self.failedCheckSystemConformity.to_bytes())
        assert isinstance(createdFailedCheckSystemConformity, FailedCheckSystemConformity)
        assert createdFailedCheckSystemConformity == self.failedCheckSystemConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemConformity, attributeName, newValue)
            assert getattr(self.failedCheckSystemConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemConformity, attributeName, badValue)
            assert getattr(self.failedCheckSystemConformity, attributeName) == newValue

            self.failedCheckSystemConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemConformity, attributeName, newValue)
            self.failedCheckSystemConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemConformity.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemConformity, attributeName)
            setattr(self.failedCheckSystemConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemConformity.check_attributes_conformity() == False
            assert self.failedCheckSystemConformity.isConform == False
            assert str(self.failedCheckSystemConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemConformity.targetId == 55
        assert self.failedCheckSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemConformity.targetClassName == source.className
        assert self.failedCheckSystemConformity.targetClassId == 12
        assert self.failedCheckSystemConformity.targetClassCode == 0x120
        assert self.failedCheckSystemConformity.targetSystemName == source.systemName
        assert self.failedCheckSystemConformity.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemConformity.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemConformity.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemConformity.set_target_from_instance(source) == False

        self.failedCheckSystemConformity.lock()
        assert self.failedCheckSystemConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedCheckSystemConformity.set_target_from_system(source) == True
        assert self.failedCheckSystemConformity.targetId == 55
        assert self.failedCheckSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemConformity.targetClassName == source.className
        assert self.failedCheckSystemConformity.targetClassId == 12
        assert self.failedCheckSystemConformity.targetClassCode == 0x120
        assert self.failedCheckSystemConformity.targetSystemName == source.systemName
        assert self.failedCheckSystemConformity.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemConformity.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemConformity.set_target_from_system(badSource) == False
        assert self.failedCheckSystemConformity.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemConformity.set_target_from_system(source) == False

        self.failedCheckSystemConformity.lock()
        assert self.failedCheckSystemConformity.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemConformity.update({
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
        assert self.failedCheckSystemConformity.stateName == "isActive"
        assert self.failedCheckSystemConformity.oldState == "old"
        assert self.failedCheckSystemConformity.newState == "new"
        assert self.failedCheckSystemConformity.targetSystemName == "new-computer"
        assert self.failedCheckSystemConformity.targetSystemMachine == "arm64"
        assert self.failedCheckSystemConformity.targetSystemComponentCount == 5
        assert self.failedCheckSystemConformity.targetId == 43
        assert self.failedCheckSystemConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemConformity.targetClassName == "NewTarget"
        assert self.failedCheckSystemConformity.targetClassId == 11
        assert self.failedCheckSystemConformity.targetClassCode == 257
        assert self.failedCheckSystemConformity.description == "updated"

        assert self.failedCheckSystemConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemConformity.update("not_a_dict") == False
        assert self.failedCheckSystemConformity.update({"readOnly": True}) == True
        assert self.failedCheckSystemConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemConformity.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemConformity.checksum
        assert "checksum" not in self.failedCheckSystemConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemConformity(readOnly=False)
        assert target.from_dict(self.failedCheckSystemConformity.to_dict()) == True
        assert target == self.failedCheckSystemConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemConformity)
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
        assert self.failedCheckSystemConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemConformity.uuid == "restored-uuid"
        assert self.failedCheckSystemConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemConformity.checksum
        assert self.failedCheckSystemConformity.restore_identity({}) == False
        assert self.failedCheckSystemConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemConformity.clone()
            assert clone.uuid != self.failedCheckSystemConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemConformity = self.build_failedCheckSystemConformity(readOnly=True)
        assert lockedFailedCheckSystemConformity.unlock() == True
        assert lockedFailedCheckSystemConformity.instanceVersion == 2
        assert lockedFailedCheckSystemConformity.unlock() == False
        assert lockedFailedCheckSystemConformity.instanceVersion == 2
