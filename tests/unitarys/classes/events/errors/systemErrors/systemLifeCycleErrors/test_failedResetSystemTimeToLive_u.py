"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedResetSystemTimeToLive import *

class Test_failedResetSystemTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetSystemTimeToLive

            attribute:
                failedResetSystemTimeToLive: class to test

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

    def build_failedResetSystemTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemTimeToLive(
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
            eventType="failedResetSystemTimeToLive",
            event="failed reset system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemTimeToLive",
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
            self.failedResetSystemTimeToLive = self.build_failedResetSystemTimeToLive()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetSystemTimeToLive, FailedResetSystemTimeToLive)
        assert isinstance(self.failedResetSystemTimeToLive, SystemLifeCycleError)
        assert isinstance(self.failedResetSystemTimeToLive, SystemError)
        assert isinstance(self.failedResetSystemTimeToLive, SystemEvent)
        assert isinstance(self.failedResetSystemTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetSystemTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetSystemTimeToLive, ClassError)
        assert isinstance(self.failedResetSystemTimeToLive, ClassEvent)
        assert isinstance(self.failedResetSystemTimeToLive, Error)
        assert isinstance(self.failedResetSystemTimeToLive, Event)
        assert isinstance(self.failedResetSystemTimeToLive, MainClass)
        assert isinstance(self.failedResetSystemTimeToLive, Exception)

        assert self.failedResetSystemTimeToLive.id == 1
        assert self.failedResetSystemTimeToLive.targetSystemName == "office-computer"
        assert self.failedResetSystemTimeToLive.targetSystemMachine == "AMD64"
        assert self.failedResetSystemTimeToLive.targetSystemComponentCount == 4
        assert self.failedResetSystemTimeToLive.targetId == 42
        assert self.failedResetSystemTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetSystemTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetSystemTimeToLive.targetClassId == 10
        assert self.failedResetSystemTimeToLive.targetClassCode == 256
        assert self.failedResetSystemTimeToLive.eventType == "failedResetSystemTimeToLive"
        assert self.failedResetSystemTimeToLive.event == "failed reset system time to live"
        assert self.failedResetSystemTimeToLive.classType == "FailedResetSystemTimeToLive"
        assert self.failedResetSystemTimeToLive.className == "FailedResetSystemTimeToLive"
        assert self.failedResetSystemTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetSystemTimeToLive = FailedResetSystemTimeToLive()
        assert defaultFailedResetSystemTimeToLive.id == 0
        assert defaultFailedResetSystemTimeToLive.readOnly == True
        assert defaultFailedResetSystemTimeToLive.targetSystemName == ""
        assert defaultFailedResetSystemTimeToLive.targetSystemMachine == ""
        assert defaultFailedResetSystemTimeToLive.targetSystemComponentCount == 0
        assert defaultFailedResetSystemTimeToLive.targetId == 0
        assert defaultFailedResetSystemTimeToLive.targetClassUuid == ""
        assert defaultFailedResetSystemTimeToLive.targetClassName == ""
        assert defaultFailedResetSystemTimeToLive.targetClassId == 0
        assert defaultFailedResetSystemTimeToLive.targetClassCode == 0
        assert defaultFailedResetSystemTimeToLive.eventType == "systemLifeCycleError"
        assert defaultFailedResetSystemTimeToLive.event == "failed reset system time to live"
        assert defaultFailedResetSystemTimeToLive.eventCode == 500
        assert defaultFailedResetSystemTimeToLive.eventLevel == 2
        assert defaultFailedResetSystemTimeToLive.classType == "FailedResetSystemTimeToLive"
        assert defaultFailedResetSystemTimeToLive.className == "FailedResetSystemTimeToLive"
        assert defaultFailedResetSystemTimeToLive.isConform == True

        with self.assertRaises(FailedResetSystemTimeToLive):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(SystemLifeCycleError):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(SystemError):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(SystemEvent):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetSystemTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetSystemTimeToLive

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
                FailedResetSystemTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetSystemTimeToLive.to_dict()
        createdFailedResetSystemTimeToLive = FailedResetSystemTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetSystemTimeToLive, FailedResetSystemTimeToLive)
        assert createdFailedResetSystemTimeToLive == self.failedResetSystemTimeToLive
        assert createdFailedResetSystemTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetSystemTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetSystemTimeToLive = FailedResetSystemTimeToLive.__init_from_json__(self.failedResetSystemTimeToLive.to_json())
        assert isinstance(createdFailedResetSystemTimeToLive, FailedResetSystemTimeToLive)
        assert createdFailedResetSystemTimeToLive == self.failedResetSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetSystemTimeToLive = FailedResetSystemTimeToLive.__init_from_bytes__(self.failedResetSystemTimeToLive.to_bytes())
        assert isinstance(createdFailedResetSystemTimeToLive, FailedResetSystemTimeToLive)
        assert createdFailedResetSystemTimeToLive == self.failedResetSystemTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedResetSystemTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetSystemTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetSystemTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetSystemTimeToLive, attributeName) == newValue

            self.failedResetSystemTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetSystemTimeToLive, attributeName, newValue)
            self.failedResetSystemTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetSystemTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedResetSystemTimeToLive, attributeName)
            setattr(self.failedResetSystemTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetSystemTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetSystemTimeToLive.check_attributes_conformity() == False
            assert self.failedResetSystemTimeToLive.isConform == False
            assert str(self.failedResetSystemTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetSystemTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetSystemTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetSystemTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemTimeToLive.targetId == 55
        assert self.failedResetSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemTimeToLive.targetClassName == source.className
        assert self.failedResetSystemTimeToLive.targetClassId == 12
        assert self.failedResetSystemTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedResetSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedResetSystemTimeToLive.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedResetSystemTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetSystemTimeToLive.targetId == 55

        source._systemName = 123
        assert self.failedResetSystemTimeToLive.set_target_from_instance(source) == False

        self.failedResetSystemTimeToLive.lock()
        assert self.failedResetSystemTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedResetSystemTimeToLive.set_target_from_system(source) == True
        assert self.failedResetSystemTimeToLive.targetId == 55
        assert self.failedResetSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemTimeToLive.targetClassName == source.className
        assert self.failedResetSystemTimeToLive.targetClassId == 12
        assert self.failedResetSystemTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemTimeToLive.targetSystemName == source.systemName
        assert self.failedResetSystemTimeToLive.targetSystemMachine == source.systemMachine
        assert self.failedResetSystemTimeToLive.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedResetSystemTimeToLive.set_target_from_system(badSource) == False
        assert self.failedResetSystemTimeToLive.targetId == 55

        source._systemName = 123
        assert self.failedResetSystemTimeToLive.set_target_from_system(source) == False

        self.failedResetSystemTimeToLive.lock()
        assert self.failedResetSystemTimeToLive.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetSystemTimeToLive.update({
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
        assert self.failedResetSystemTimeToLive.targetSystemName == "new-computer"
        assert self.failedResetSystemTimeToLive.targetSystemMachine == "arm64"
        assert self.failedResetSystemTimeToLive.targetSystemComponentCount == 5
        assert self.failedResetSystemTimeToLive.targetId == 43
        assert self.failedResetSystemTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetSystemTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetSystemTimeToLive.targetClassId == 11
        assert self.failedResetSystemTimeToLive.targetClassCode == 257
        assert self.failedResetSystemTimeToLive.description == "updated"

        assert self.failedResetSystemTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetSystemTimeToLive.update("not_a_dict") == False
        assert self.failedResetSystemTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetSystemTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetSystemTimeToLive.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedResetSystemTimeToLive.checksum
        assert "checksum" not in self.failedResetSystemTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetSystemTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetSystemTimeToLive.to_dict()) == True
        assert target == self.failedResetSystemTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetSystemTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetSystemTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetSystemTimeToLive)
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
        assert self.failedResetSystemTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetSystemTimeToLive.uuid == "restored-uuid"
        assert self.failedResetSystemTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetSystemTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetSystemTimeToLive.checksum
        assert self.failedResetSystemTimeToLive.restore_identity({}) == False
        assert self.failedResetSystemTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetSystemTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetSystemTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetSystemTimeToLive.clone()
            assert clone.uuid != self.failedResetSystemTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetSystemTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetSystemTimeToLive = self.build_failedResetSystemTimeToLive(readOnly=True)
        assert lockedFailedResetSystemTimeToLive.unlock() == True
        assert lockedFailedResetSystemTimeToLive.instanceVersion == 2
        assert lockedFailedResetSystemTimeToLive.unlock() == False
        assert lockedFailedResetSystemTimeToLive.instanceVersion == 2
