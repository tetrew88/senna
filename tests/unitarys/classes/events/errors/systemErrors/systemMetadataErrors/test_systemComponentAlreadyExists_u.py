"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentAlreadyExists import *

class Test_systemComponentAlreadyExists_u(unittest.TestCase):
    """
        testing class of the SystemComponentAlreadyExists

            attribute:
                systemComponentAlreadyExists: class to test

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

    def build_systemComponentAlreadyExists(self, readOnly: bool = False):
        return SystemComponentAlreadyExists(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAlreadyExists",
            event="system component already exists",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAlreadyExists",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAlreadyExists",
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
            self.systemComponentAlreadyExists = self.build_systemComponentAlreadyExists()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAlreadyExists, SystemComponentAlreadyExists)
        assert isinstance(self.systemComponentAlreadyExists, SystemMetadataError)
        assert isinstance(self.systemComponentAlreadyExists, SystemError)
        assert isinstance(self.systemComponentAlreadyExists, SystemEvent)
        assert isinstance(self.systemComponentAlreadyExists, ClassMetadataError)
        assert isinstance(self.systemComponentAlreadyExists, ClassMetadataEvent)
        assert isinstance(self.systemComponentAlreadyExists, ClassError)
        assert isinstance(self.systemComponentAlreadyExists, ClassEvent)
        assert isinstance(self.systemComponentAlreadyExists, Error)
        assert isinstance(self.systemComponentAlreadyExists, Event)
        assert isinstance(self.systemComponentAlreadyExists, MainClass)
        assert isinstance(self.systemComponentAlreadyExists, Exception)

        assert self.systemComponentAlreadyExists.id == 1
        assert self.systemComponentAlreadyExists.metadataField == "description"
        assert self.systemComponentAlreadyExists.modifiedKeys == ["description"]
        assert self.systemComponentAlreadyExists.targetSystemName == "office-computer"
        assert self.systemComponentAlreadyExists.targetSystemMachine == "AMD64"
        assert self.systemComponentAlreadyExists.targetSystemComponentCount == 4
        assert self.systemComponentAlreadyExists.targetId == 42
        assert self.systemComponentAlreadyExists.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAlreadyExists.targetClassName == "TestTarget"
        assert self.systemComponentAlreadyExists.targetClassId == 10
        assert self.systemComponentAlreadyExists.targetClassCode == 256
        assert self.systemComponentAlreadyExists.eventType == "systemComponentAlreadyExists"
        assert self.systemComponentAlreadyExists.event == "system component already exists"
        assert self.systemComponentAlreadyExists.classType == "SystemComponentAlreadyExists"
        assert self.systemComponentAlreadyExists.className == "SystemComponentAlreadyExists"
        assert self.systemComponentAlreadyExists.isConform == True

    def test_creation(self):
        defaultSystemComponentAlreadyExists = SystemComponentAlreadyExists()
        assert defaultSystemComponentAlreadyExists.id == 0
        assert defaultSystemComponentAlreadyExists.readOnly == True
        assert defaultSystemComponentAlreadyExists.metadataField == "systemComponents"
        assert defaultSystemComponentAlreadyExists.modifiedKeys == []
        assert defaultSystemComponentAlreadyExists.targetSystemName == ""
        assert defaultSystemComponentAlreadyExists.targetSystemMachine == ""
        assert defaultSystemComponentAlreadyExists.targetSystemComponentCount == 0
        assert defaultSystemComponentAlreadyExists.targetId == 0
        assert defaultSystemComponentAlreadyExists.targetClassUuid == ""
        assert defaultSystemComponentAlreadyExists.targetClassName == ""
        assert defaultSystemComponentAlreadyExists.targetClassId == 0
        assert defaultSystemComponentAlreadyExists.targetClassCode == 0
        assert defaultSystemComponentAlreadyExists.eventType == "systemMetadataError"
        assert defaultSystemComponentAlreadyExists.event == "system component already exists"
        assert defaultSystemComponentAlreadyExists.eventCode == 409
        assert defaultSystemComponentAlreadyExists.eventLevel == 2
        assert defaultSystemComponentAlreadyExists.classType == "SystemComponentAlreadyExists"
        assert defaultSystemComponentAlreadyExists.className == "SystemComponentAlreadyExists"
        assert defaultSystemComponentAlreadyExists.isConform == True

        with self.assertRaises(SystemComponentAlreadyExists):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(SystemMetadataError):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(SystemError):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(SystemEvent):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(ClassMetadataError):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(ClassError):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(Error):
            raise defaultSystemComponentAlreadyExists
        with self.assertRaises(Event):
            raise defaultSystemComponentAlreadyExists

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                SystemComponentAlreadyExists(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAlreadyExists.to_dict()
        createdSystemComponentAlreadyExists = SystemComponentAlreadyExists.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAlreadyExists, SystemComponentAlreadyExists)
        assert createdSystemComponentAlreadyExists == self.systemComponentAlreadyExists
        assert createdSystemComponentAlreadyExists.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAlreadyExists.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAlreadyExists.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAlreadyExists = SystemComponentAlreadyExists.__init_from_json__(self.systemComponentAlreadyExists.to_json())
        assert isinstance(createdSystemComponentAlreadyExists, SystemComponentAlreadyExists)
        assert createdSystemComponentAlreadyExists == self.systemComponentAlreadyExists

        with self.assertRaises(TypeError):
            SystemComponentAlreadyExists.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAlreadyExists.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAlreadyExists = SystemComponentAlreadyExists.__init_from_bytes__(self.systemComponentAlreadyExists.to_bytes())
        assert isinstance(createdSystemComponentAlreadyExists, SystemComponentAlreadyExists)
        assert createdSystemComponentAlreadyExists == self.systemComponentAlreadyExists

        with self.assertRaises(TypeError):
            SystemComponentAlreadyExists.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAlreadyExists.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentAlreadyExists, attributeName, newValue)
            assert getattr(self.systemComponentAlreadyExists, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAlreadyExists, attributeName, badValue)
            assert getattr(self.systemComponentAlreadyExists, attributeName) == newValue

            self.systemComponentAlreadyExists.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAlreadyExists, attributeName, newValue)
            self.systemComponentAlreadyExists.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAlreadyExists.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentAlreadyExists, attributeName)
            setattr(self.systemComponentAlreadyExists, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAlreadyExists, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAlreadyExists.check_attributes_conformity() == False
            assert self.systemComponentAlreadyExists.isConform == False
            assert str(self.systemComponentAlreadyExists) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAlreadyExists, f"_{attributeName}", value)
            assert getattr(self.systemComponentAlreadyExists, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAlreadyExists.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAlreadyExists.set_target_from_instance(source) == True
        assert self.systemComponentAlreadyExists.targetId == 55
        assert self.systemComponentAlreadyExists.targetClassUuid == source.uuid
        assert self.systemComponentAlreadyExists.targetClassName == source.className
        assert self.systemComponentAlreadyExists.targetClassId == 12
        assert self.systemComponentAlreadyExists.targetClassCode == 0x120
        assert self.systemComponentAlreadyExists.targetSystemName == source.systemName
        assert self.systemComponentAlreadyExists.targetSystemMachine == source.systemMachine
        assert self.systemComponentAlreadyExists.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentAlreadyExists.set_target_from_instance(badSource) == False
        assert self.systemComponentAlreadyExists.targetId == 55

        source._systemName = 123
        assert self.systemComponentAlreadyExists.set_target_from_instance(source) == False

        self.systemComponentAlreadyExists.lock()
        assert self.systemComponentAlreadyExists.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComponentAlreadyExists.set_target_from_system(source) == True
        assert self.systemComponentAlreadyExists.targetId == 55
        assert self.systemComponentAlreadyExists.targetClassUuid == source.uuid
        assert self.systemComponentAlreadyExists.targetClassName == source.className
        assert self.systemComponentAlreadyExists.targetClassId == 12
        assert self.systemComponentAlreadyExists.targetClassCode == 0x120
        assert self.systemComponentAlreadyExists.targetSystemName == source.systemName
        assert self.systemComponentAlreadyExists.targetSystemMachine == source.systemMachine
        assert self.systemComponentAlreadyExists.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentAlreadyExists.set_target_from_system(badSource) == False
        assert self.systemComponentAlreadyExists.targetId == 55

        source._systemName = 123
        assert self.systemComponentAlreadyExists.set_target_from_system(source) == False

        self.systemComponentAlreadyExists.lock()
        assert self.systemComponentAlreadyExists.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAlreadyExists.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.systemComponentAlreadyExists.metadataField == "tags"
        assert self.systemComponentAlreadyExists.modifiedKeys == ["tags"]
        assert self.systemComponentAlreadyExists.targetSystemName == "new-computer"
        assert self.systemComponentAlreadyExists.targetSystemMachine == "arm64"
        assert self.systemComponentAlreadyExists.targetSystemComponentCount == 5
        assert self.systemComponentAlreadyExists.targetId == 43
        assert self.systemComponentAlreadyExists.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAlreadyExists.targetClassName == "NewTarget"
        assert self.systemComponentAlreadyExists.targetClassId == 11
        assert self.systemComponentAlreadyExists.targetClassCode == 257
        assert self.systemComponentAlreadyExists.description == "updated"

        assert self.systemComponentAlreadyExists.update({"unknownKey": 1}) == False
        assert self.systemComponentAlreadyExists.update("not_a_dict") == False
        assert self.systemComponentAlreadyExists.update({"readOnly": True}) == True
        assert self.systemComponentAlreadyExists.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAlreadyExists.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentAlreadyExists.checksum
        assert "checksum" not in self.systemComponentAlreadyExists.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAlreadyExists(readOnly=False)
        assert target.from_dict(self.systemComponentAlreadyExists.to_dict()) == True
        assert target == self.systemComponentAlreadyExists

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAlreadyExists.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAlreadyExists.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAlreadyExists)
        assert "metadataField: description" in text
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
        assert self.systemComponentAlreadyExists.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAlreadyExists.uuid == "restored-uuid"
        assert self.systemComponentAlreadyExists.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAlreadyExists.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAlreadyExists.checksum
        assert self.systemComponentAlreadyExists.restore_identity({}) == False
        assert self.systemComponentAlreadyExists.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAlreadyExists.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAlreadyExists.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAlreadyExists.clone()
            assert clone.uuid != self.systemComponentAlreadyExists.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAlreadyExists.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAlreadyExists = self.build_systemComponentAlreadyExists(readOnly=True)
        assert lockedSystemComponentAlreadyExists.unlock() == True
        assert lockedSystemComponentAlreadyExists.instanceVersion == 2
        assert lockedSystemComponentAlreadyExists.unlock() == False
        assert lockedSystemComponentAlreadyExists.instanceVersion == 2
