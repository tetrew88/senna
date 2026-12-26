"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *

class Test_systemDeserialized_u(unittest.TestCase):
    """
        testing class of the SystemDeserialized

            attribute:
                systemDeserialized: class to test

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

    def build_systemDeserialized(self, readOnly: bool = False):
        return SystemDeserialized(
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
            eventType="systemDeserialized",
            event="system deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDeserialized",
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
            self.systemDeserialized = self.build_systemDeserialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemDeserialized, SystemDeserialized)
        assert isinstance(self.systemDeserialized, SystemSerializationEvent)
        assert isinstance(self.systemDeserialized, SystemEvent)
        assert isinstance(self.systemDeserialized, ClassSerializationEvent)
        assert isinstance(self.systemDeserialized, ClassEvent)
        assert isinstance(self.systemDeserialized, Event)
        assert isinstance(self.systemDeserialized, MainClass)
        assert isinstance(self.systemDeserialized, Exception)

        assert self.systemDeserialized.id == 1
        assert self.systemDeserialized.serializationFormat == "json"
        assert self.systemDeserialized.targetSystemName == "office-computer"
        assert self.systemDeserialized.targetSystemMachine == "AMD64"
        assert self.systemDeserialized.targetSystemComponentCount == 4
        assert self.systemDeserialized.targetId == 42
        assert self.systemDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.systemDeserialized.targetClassName == "TestTarget"
        assert self.systemDeserialized.targetClassId == 10
        assert self.systemDeserialized.targetClassCode == 256
        assert self.systemDeserialized.eventType == "systemDeserialized"
        assert self.systemDeserialized.event == "system deserialized"
        assert self.systemDeserialized.classType == "SystemDeserialized"
        assert self.systemDeserialized.className == "SystemDeserialized"
        assert self.systemDeserialized.isConform == True

    def test_creation(self):
        defaultSystemDeserialized = SystemDeserialized()
        assert defaultSystemDeserialized.id == 0
        assert defaultSystemDeserialized.readOnly == True
        assert defaultSystemDeserialized.serializationFormat == "json"
        assert defaultSystemDeserialized.targetSystemName == ""
        assert defaultSystemDeserialized.targetSystemMachine == ""
        assert defaultSystemDeserialized.targetSystemComponentCount == 0
        assert defaultSystemDeserialized.targetId == 0
        assert defaultSystemDeserialized.targetClassUuid == ""
        assert defaultSystemDeserialized.targetClassName == ""
        assert defaultSystemDeserialized.targetClassId == 0
        assert defaultSystemDeserialized.targetClassCode == 0
        assert defaultSystemDeserialized.eventType == "systemSerializationEvent"
        assert defaultSystemDeserialized.event == "system deserialized"
        assert defaultSystemDeserialized.eventCode == 0
        assert defaultSystemDeserialized.eventLevel == 0
        assert defaultSystemDeserialized.classType == "SystemDeserialized"
        assert defaultSystemDeserialized.className == "SystemDeserialized"
        assert defaultSystemDeserialized.isConform == True

        with self.assertRaises(SystemDeserialized):
            raise defaultSystemDeserialized
        with self.assertRaises(SystemSerializationEvent):
            raise defaultSystemDeserialized
        with self.assertRaises(SystemEvent):
            raise defaultSystemDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultSystemDeserialized
        with self.assertRaises(Event):
            raise defaultSystemDeserialized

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
                SystemDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemDeserialized.to_dict()
        createdSystemDeserialized = SystemDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdSystemDeserialized, SystemDeserialized)
        assert createdSystemDeserialized == self.systemDeserialized
        assert createdSystemDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemDeserialized = SystemDeserialized.__init_from_json__(self.systemDeserialized.to_json())
        assert isinstance(createdSystemDeserialized, SystemDeserialized)
        assert createdSystemDeserialized == self.systemDeserialized

        with self.assertRaises(TypeError):
            SystemDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemDeserialized = SystemDeserialized.__init_from_bytes__(self.systemDeserialized.to_bytes())
        assert isinstance(createdSystemDeserialized, SystemDeserialized)
        assert createdSystemDeserialized == self.systemDeserialized

        with self.assertRaises(TypeError):
            SystemDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemDeserialized, attributeName, newValue)
            assert getattr(self.systemDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemDeserialized, attributeName, badValue)
            assert getattr(self.systemDeserialized, attributeName) == newValue

            self.systemDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemDeserialized, attributeName, newValue)
            self.systemDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemDeserialized.check_attributes_conformity() == True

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
            value = getattr(self.systemDeserialized, attributeName)
            setattr(self.systemDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.systemDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.systemDeserialized.check_attributes_conformity() == False
            assert self.systemDeserialized.isConform == False
            assert str(self.systemDeserialized) == NOT_CONFORM_TEXT

            setattr(self.systemDeserialized, f"_{attributeName}", value)
            assert getattr(self.systemDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.systemDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemDeserialized.set_target_from_instance(source) == True
        assert self.systemDeserialized.targetId == 55
        assert self.systemDeserialized.targetClassUuid == source.uuid
        assert self.systemDeserialized.targetClassName == source.className
        assert self.systemDeserialized.targetClassId == 12
        assert self.systemDeserialized.targetClassCode == 0x120
        assert self.systemDeserialized.targetSystemName == source.systemName
        assert self.systemDeserialized.targetSystemMachine == source.systemMachine
        assert self.systemDeserialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDeserialized.set_target_from_instance(badSource) == False
        assert self.systemDeserialized.targetId == 55

        source._systemName = 123
        assert self.systemDeserialized.set_target_from_instance(source) == False

        self.systemDeserialized.lock()
        assert self.systemDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemDeserialized.set_target_from_system(source) == True
        assert self.systemDeserialized.targetId == 55
        assert self.systemDeserialized.targetClassUuid == source.uuid
        assert self.systemDeserialized.targetClassName == source.className
        assert self.systemDeserialized.targetClassId == 12
        assert self.systemDeserialized.targetClassCode == 0x120
        assert self.systemDeserialized.targetSystemName == source.systemName
        assert self.systemDeserialized.targetSystemMachine == source.systemMachine
        assert self.systemDeserialized.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDeserialized.set_target_from_system(badSource) == False
        assert self.systemDeserialized.targetId == 55

        source._systemName = 123
        assert self.systemDeserialized.set_target_from_system(source) == False

        self.systemDeserialized.lock()
        assert self.systemDeserialized.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemDeserialized.update({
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
        assert self.systemDeserialized.serializationFormat == "bytes"
        assert self.systemDeserialized.targetSystemName == "new-computer"
        assert self.systemDeserialized.targetSystemMachine == "arm64"
        assert self.systemDeserialized.targetSystemComponentCount == 5
        assert self.systemDeserialized.targetId == 43
        assert self.systemDeserialized.targetClassUuid == "new-target-uuid"
        assert self.systemDeserialized.targetClassName == "NewTarget"
        assert self.systemDeserialized.targetClassId == 11
        assert self.systemDeserialized.targetClassCode == 257
        assert self.systemDeserialized.description == "updated"

        assert self.systemDeserialized.update({"unknownKey": 1}) == False
        assert self.systemDeserialized.update("not_a_dict") == False
        assert self.systemDeserialized.update({"readOnly": True}) == True
        assert self.systemDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemDeserialized.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemDeserialized.checksum
        assert "checksum" not in self.systemDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemDeserialized(readOnly=False)
        assert target.from_dict(self.systemDeserialized.to_dict()) == True
        assert target == self.systemDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemDeserialized)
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
        assert self.systemDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemDeserialized.uuid == "restored-uuid"
        assert self.systemDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemDeserialized.checksum
        assert self.systemDeserialized.restore_identity({}) == False
        assert self.systemDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemDeserialized.clone()
            assert clone.uuid != self.systemDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemDeserialized = self.build_systemDeserialized(readOnly=True)
        assert lockedSystemDeserialized.unlock() == True
        assert lockedSystemDeserialized.instanceVersion == 2
        assert lockedSystemDeserialized.unlock() == False
        assert lockedSystemDeserialized.instanceVersion == 2
