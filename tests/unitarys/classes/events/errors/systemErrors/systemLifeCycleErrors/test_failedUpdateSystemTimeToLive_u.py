"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystemTimeToLive import *

class Test_failedUpdateSystemTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemTimeToLive

            attribute:
                failedUpdateSystemTimeToLive: class to test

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

    def build_failedUpdateSystemTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemTimeToLive(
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
            eventType="failedUpdateSystemTimeToLive",
            event="failed update system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemTimeToLive",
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
            self.failedUpdateSystemTimeToLive = self.build_failedUpdateSystemTimeToLive()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemTimeToLive, FailedUpdateSystemTimeToLive)
        assert isinstance(self.failedUpdateSystemTimeToLive, SystemLifeCycleError)
        assert isinstance(self.failedUpdateSystemTimeToLive, SystemError)
        assert isinstance(self.failedUpdateSystemTimeToLive, SystemEvent)
        assert isinstance(self.failedUpdateSystemTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystemTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystemTimeToLive, ClassError)
        assert isinstance(self.failedUpdateSystemTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateSystemTimeToLive, Error)
        assert isinstance(self.failedUpdateSystemTimeToLive, Event)
        assert isinstance(self.failedUpdateSystemTimeToLive, MainClass)
        assert isinstance(self.failedUpdateSystemTimeToLive, Exception)

        assert self.failedUpdateSystemTimeToLive.id == 1
        assert self.failedUpdateSystemTimeToLive.targetSystemName == "office-computer"
        assert self.failedUpdateSystemTimeToLive.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemTimeToLive.targetSystemComponentCount == 4
        assert self.failedUpdateSystemTimeToLive.targetId == 42
        assert self.failedUpdateSystemTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateSystemTimeToLive.targetClassId == 10
        assert self.failedUpdateSystemTimeToLive.targetClassCode == 256
        assert self.failedUpdateSystemTimeToLive.eventType == "failedUpdateSystemTimeToLive"
        assert self.failedUpdateSystemTimeToLive.event == "failed update system time to live"
        assert self.failedUpdateSystemTimeToLive.classType == "FailedUpdateSystemTimeToLive"
        assert self.failedUpdateSystemTimeToLive.className == "FailedUpdateSystemTimeToLive"
        assert self.failedUpdateSystemTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemTimeToLive = FailedUpdateSystemTimeToLive()
        assert defaultFailedUpdateSystemTimeToLive.id == 0
        assert defaultFailedUpdateSystemTimeToLive.readOnly == True
        assert defaultFailedUpdateSystemTimeToLive.targetSystemName == ""
        assert defaultFailedUpdateSystemTimeToLive.targetSystemMachine == ""
        assert defaultFailedUpdateSystemTimeToLive.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemTimeToLive.targetId == 0
        assert defaultFailedUpdateSystemTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateSystemTimeToLive.targetClassName == ""
        assert defaultFailedUpdateSystemTimeToLive.targetClassId == 0
        assert defaultFailedUpdateSystemTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateSystemTimeToLive.eventType == "systemLifeCycleError"
        assert defaultFailedUpdateSystemTimeToLive.event == "failed update system time to live"
        assert defaultFailedUpdateSystemTimeToLive.eventCode == 500
        assert defaultFailedUpdateSystemTimeToLive.eventLevel == 2
        assert defaultFailedUpdateSystemTimeToLive.classType == "FailedUpdateSystemTimeToLive"
        assert defaultFailedUpdateSystemTimeToLive.className == "FailedUpdateSystemTimeToLive"
        assert defaultFailedUpdateSystemTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateSystemTimeToLive):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemTimeToLive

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
                FailedUpdateSystemTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemTimeToLive.to_dict()
        createdFailedUpdateSystemTimeToLive = FailedUpdateSystemTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemTimeToLive, FailedUpdateSystemTimeToLive)
        assert createdFailedUpdateSystemTimeToLive == self.failedUpdateSystemTimeToLive
        assert createdFailedUpdateSystemTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemTimeToLive = FailedUpdateSystemTimeToLive.__init_from_json__(self.failedUpdateSystemTimeToLive.to_json())
        assert isinstance(createdFailedUpdateSystemTimeToLive, FailedUpdateSystemTimeToLive)
        assert createdFailedUpdateSystemTimeToLive == self.failedUpdateSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemTimeToLive = FailedUpdateSystemTimeToLive.__init_from_bytes__(self.failedUpdateSystemTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateSystemTimeToLive, FailedUpdateSystemTimeToLive)
        assert createdFailedUpdateSystemTimeToLive == self.failedUpdateSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateSystemTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateSystemTimeToLive, attributeName) == newValue

            self.failedUpdateSystemTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemTimeToLive, attributeName, newValue)
            self.failedUpdateSystemTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemTimeToLive, attributeName)
            setattr(self.failedUpdateSystemTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateSystemTimeToLive.isConform == False
            assert str(self.failedUpdateSystemTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateSystemTimeToLive.targetId == 55
        assert self.failedUpdateSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedUpdateSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTimeToLive.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemTimeToLive.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateSystemTimeToLive.lock()
        assert self.failedUpdateSystemTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemTimeToLive.set_target_from_system(source) == True
        assert self.failedUpdateSystemTimeToLive.targetId == 55
        assert self.failedUpdateSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedUpdateSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTimeToLive.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemTimeToLive.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemTimeToLive.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemTimeToLive.set_target_from_system(source) == False

        self.failedUpdateSystemTimeToLive.lock()
        assert self.failedUpdateSystemTimeToLive.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemTimeToLive.update({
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
        assert self.failedUpdateSystemTimeToLive.targetSystemName == "new-computer"
        assert self.failedUpdateSystemTimeToLive.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemTimeToLive.targetSystemComponentCount == 5
        assert self.failedUpdateSystemTimeToLive.targetId == 43
        assert self.failedUpdateSystemTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateSystemTimeToLive.targetClassId == 11
        assert self.failedUpdateSystemTimeToLive.targetClassCode == 257
        assert self.failedUpdateSystemTimeToLive.description == "updated"

        assert self.failedUpdateSystemTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateSystemTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateSystemTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemTimeToLive.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemTimeToLive.checksum
        assert "checksum" not in self.failedUpdateSystemTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemTimeToLive.to_dict()) == True
        assert target == self.failedUpdateSystemTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemTimeToLive)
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
        assert self.failedUpdateSystemTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateSystemTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemTimeToLive.checksum
        assert self.failedUpdateSystemTimeToLive.restore_identity({}) == False
        assert self.failedUpdateSystemTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemTimeToLive.clone()
            assert clone.uuid != self.failedUpdateSystemTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemTimeToLive = self.build_failedUpdateSystemTimeToLive(readOnly=True)
        assert lockedFailedUpdateSystemTimeToLive.unlock() == True
        assert lockedFailedUpdateSystemTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateSystemTimeToLive.unlock() == False
        assert lockedFailedUpdateSystemTimeToLive.instanceVersion == 2
