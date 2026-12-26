"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedSerializeSystem import *

class Test_failedSerializeSystem_u(unittest.TestCase):
    """
        testing class of the FailedSerializeSystem

            attribute:
                failedSerializeSystem: class to test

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

    def build_failedSerializeSystem(self, readOnly: bool = False):
        return FailedSerializeSystem(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedSerializeSystem",
            event="failed serialize system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystem",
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
            self.failedSerializeSystem = self.build_failedSerializeSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeSystem, FailedSerializeSystem)
        assert isinstance(self.failedSerializeSystem, SystemSerializationError)
        assert isinstance(self.failedSerializeSystem, SystemError)
        assert isinstance(self.failedSerializeSystem, SystemEvent)
        assert isinstance(self.failedSerializeSystem, ClassSerializationError)
        assert isinstance(self.failedSerializeSystem, ClassSerializationEvent)
        assert isinstance(self.failedSerializeSystem, ClassError)
        assert isinstance(self.failedSerializeSystem, ClassEvent)
        assert isinstance(self.failedSerializeSystem, Error)
        assert isinstance(self.failedSerializeSystem, Event)
        assert isinstance(self.failedSerializeSystem, MainClass)
        assert isinstance(self.failedSerializeSystem, Exception)

        assert self.failedSerializeSystem.id == 1
        assert self.failedSerializeSystem.serializationFormat == "json"
        assert self.failedSerializeSystem.targetSystemName == "office-computer"
        assert self.failedSerializeSystem.targetSystemMachine == "AMD64"
        assert self.failedSerializeSystem.targetSystemComponentCount == 4
        assert self.failedSerializeSystem.targetId == 42
        assert self.failedSerializeSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeSystem.targetClassName == "TestTarget"
        assert self.failedSerializeSystem.targetClassId == 10
        assert self.failedSerializeSystem.targetClassCode == 256
        assert self.failedSerializeSystem.eventType == "failedSerializeSystem"
        assert self.failedSerializeSystem.event == "failed serialize system"
        assert self.failedSerializeSystem.classType == "FailedSerializeSystem"
        assert self.failedSerializeSystem.className == "FailedSerializeSystem"
        assert self.failedSerializeSystem.isConform == True

    def test_creation(self):
        defaultFailedSerializeSystem = FailedSerializeSystem()
        assert defaultFailedSerializeSystem.id == 0
        assert defaultFailedSerializeSystem.readOnly == True
        assert defaultFailedSerializeSystem.serializationFormat == "json"
        assert defaultFailedSerializeSystem.targetSystemName == ""
        assert defaultFailedSerializeSystem.targetSystemMachine == ""
        assert defaultFailedSerializeSystem.targetSystemComponentCount == 0
        assert defaultFailedSerializeSystem.targetId == 0
        assert defaultFailedSerializeSystem.targetClassUuid == ""
        assert defaultFailedSerializeSystem.targetClassName == ""
        assert defaultFailedSerializeSystem.targetClassId == 0
        assert defaultFailedSerializeSystem.targetClassCode == 0
        assert defaultFailedSerializeSystem.eventType == "systemSerializationError"
        assert defaultFailedSerializeSystem.event == "failed serialize system"
        assert defaultFailedSerializeSystem.eventCode == 500
        assert defaultFailedSerializeSystem.eventLevel == 2
        assert defaultFailedSerializeSystem.classType == "FailedSerializeSystem"
        assert defaultFailedSerializeSystem.className == "FailedSerializeSystem"
        assert defaultFailedSerializeSystem.isConform == True

        with self.assertRaises(FailedSerializeSystem):
            raise defaultFailedSerializeSystem
        with self.assertRaises(SystemSerializationError):
            raise defaultFailedSerializeSystem
        with self.assertRaises(SystemError):
            raise defaultFailedSerializeSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedSerializeSystem
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeSystem
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeSystem
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeSystem
        with self.assertRaises(Error):
            raise defaultFailedSerializeSystem
        with self.assertRaises(Event):
            raise defaultFailedSerializeSystem

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                FailedSerializeSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeSystem.to_dict()
        createdFailedSerializeSystem = FailedSerializeSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeSystem, FailedSerializeSystem)
        assert createdFailedSerializeSystem == self.failedSerializeSystem
        assert createdFailedSerializeSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeSystem = FailedSerializeSystem.__init_from_json__(self.failedSerializeSystem.to_json())
        assert isinstance(createdFailedSerializeSystem, FailedSerializeSystem)
        assert createdFailedSerializeSystem == self.failedSerializeSystem

        with self.assertRaises(TypeError):
            FailedSerializeSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeSystem = FailedSerializeSystem.__init_from_bytes__(self.failedSerializeSystem.to_bytes())
        assert isinstance(createdFailedSerializeSystem, FailedSerializeSystem)
        assert createdFailedSerializeSystem == self.failedSerializeSystem

        with self.assertRaises(TypeError):
            FailedSerializeSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedSerializeSystem, attributeName, newValue)
            assert getattr(self.failedSerializeSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeSystem, attributeName, badValue)
            assert getattr(self.failedSerializeSystem, attributeName) == newValue

            self.failedSerializeSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeSystem, attributeName, newValue)
            self.failedSerializeSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedSerializeSystem, attributeName)
            setattr(self.failedSerializeSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeSystem.check_attributes_conformity() == False
            assert self.failedSerializeSystem.isConform == False
            assert str(self.failedSerializeSystem) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeSystem, f"_{attributeName}", value)
            assert getattr(self.failedSerializeSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeSystem.set_target_from_instance(source) == True
        assert self.failedSerializeSystem.targetId == 55
        assert self.failedSerializeSystem.targetClassUuid == source.uuid
        assert self.failedSerializeSystem.targetClassName == source.className
        assert self.failedSerializeSystem.targetClassId == 12
        assert self.failedSerializeSystem.targetClassCode == 0x120
        assert self.failedSerializeSystem.targetSystemName == source.systemName
        assert self.failedSerializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedSerializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedSerializeSystem.set_target_from_instance(badSource) == False
        assert self.failedSerializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedSerializeSystem.set_target_from_instance(source) == False

        self.failedSerializeSystem.lock()
        assert self.failedSerializeSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedSerializeSystem.set_target_from_system(source) == True
        assert self.failedSerializeSystem.targetId == 55
        assert self.failedSerializeSystem.targetClassUuid == source.uuid
        assert self.failedSerializeSystem.targetClassName == source.className
        assert self.failedSerializeSystem.targetClassId == 12
        assert self.failedSerializeSystem.targetClassCode == 0x120
        assert self.failedSerializeSystem.targetSystemName == source.systemName
        assert self.failedSerializeSystem.targetSystemMachine == source.systemMachine
        assert self.failedSerializeSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedSerializeSystem.set_target_from_system(badSource) == False
        assert self.failedSerializeSystem.targetId == 55

        source._systemName = 123
        assert self.failedSerializeSystem.set_target_from_system(source) == False

        self.failedSerializeSystem.lock()
        assert self.failedSerializeSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeSystem.update({
            "serializationFormat": "bytes",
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
        assert self.failedSerializeSystem.serializationFormat == "bytes"
        assert self.failedSerializeSystem.targetSystemName == "new-computer"
        assert self.failedSerializeSystem.targetSystemMachine == "arm64"
        assert self.failedSerializeSystem.targetSystemComponentCount == 5
        assert self.failedSerializeSystem.targetId == 43
        assert self.failedSerializeSystem.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeSystem.targetClassName == "NewTarget"
        assert self.failedSerializeSystem.targetClassId == 11
        assert self.failedSerializeSystem.targetClassCode == 257
        assert self.failedSerializeSystem.description == "updated"

        assert self.failedSerializeSystem.update({"unknownKey": 1}) == False
        assert self.failedSerializeSystem.update("not_a_dict") == False
        assert self.failedSerializeSystem.update({"readOnly": True}) == True
        assert self.failedSerializeSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeSystem.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedSerializeSystem.checksum
        assert "checksum" not in self.failedSerializeSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeSystem(readOnly=False)
        assert target.from_dict(self.failedSerializeSystem.to_dict()) == True
        assert target == self.failedSerializeSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeSystem)
        assert "serializationFormat: json" in text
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
        assert self.failedSerializeSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeSystem.uuid == "restored-uuid"
        assert self.failedSerializeSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeSystem.checksum
        assert self.failedSerializeSystem.restore_identity({}) == False
        assert self.failedSerializeSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeSystem.clone()
            assert clone.uuid != self.failedSerializeSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeSystem = self.build_failedSerializeSystem(readOnly=True)
        assert lockedFailedSerializeSystem.unlock() == True
        assert lockedFailedSerializeSystem.instanceVersion == 2
        assert lockedFailedSerializeSystem.unlock() == False
        assert lockedFailedSerializeSystem.instanceVersion == 2
