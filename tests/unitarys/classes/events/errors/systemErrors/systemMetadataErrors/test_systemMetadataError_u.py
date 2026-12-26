"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemMetadataError import *

class Test_systemMetadataError_u(unittest.TestCase):
    """
        testing class of the SystemMetadataError

            attribute:
                systemMetadataError: class to test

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

    def build_systemMetadataError(self, readOnly: bool = False):
        return SystemMetadataError(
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
            eventType="systemMetadataError",
            event="system metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemMetadataError",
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
            self.systemMetadataError = self.build_systemMetadataError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemMetadataError, SystemMetadataError)
        assert isinstance(self.systemMetadataError, SystemError)
        assert isinstance(self.systemMetadataError, SystemEvent)
        assert isinstance(self.systemMetadataError, ClassMetadataError)
        assert isinstance(self.systemMetadataError, ClassMetadataEvent)
        assert isinstance(self.systemMetadataError, ClassError)
        assert isinstance(self.systemMetadataError, ClassEvent)
        assert isinstance(self.systemMetadataError, Error)
        assert isinstance(self.systemMetadataError, Event)
        assert isinstance(self.systemMetadataError, MainClass)
        assert isinstance(self.systemMetadataError, Exception)

        assert self.systemMetadataError.id == 1
        assert self.systemMetadataError.metadataField == "description"
        assert self.systemMetadataError.modifiedKeys == ["description"]
        assert self.systemMetadataError.targetSystemName == "office-computer"
        assert self.systemMetadataError.targetSystemMachine == "AMD64"
        assert self.systemMetadataError.targetSystemComponentCount == 4
        assert self.systemMetadataError.targetId == 42
        assert self.systemMetadataError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemMetadataError.targetClassName == "TestTarget"
        assert self.systemMetadataError.targetClassId == 10
        assert self.systemMetadataError.targetClassCode == 256
        assert self.systemMetadataError.eventType == "systemMetadataError"
        assert self.systemMetadataError.event == "system metadata error"
        assert self.systemMetadataError.classType == "SystemMetadataError"
        assert self.systemMetadataError.className == "SystemMetadataError"
        assert self.systemMetadataError.isConform == True

    def test_creation(self):
        defaultSystemMetadataError = SystemMetadataError()
        assert defaultSystemMetadataError.id == 0
        assert defaultSystemMetadataError.readOnly == True
        assert defaultSystemMetadataError.metadataField == ""
        assert defaultSystemMetadataError.modifiedKeys == []
        assert defaultSystemMetadataError.targetSystemName == ""
        assert defaultSystemMetadataError.targetSystemMachine == ""
        assert defaultSystemMetadataError.targetSystemComponentCount == 0
        assert defaultSystemMetadataError.targetId == 0
        assert defaultSystemMetadataError.targetClassUuid == ""
        assert defaultSystemMetadataError.targetClassName == ""
        assert defaultSystemMetadataError.targetClassId == 0
        assert defaultSystemMetadataError.targetClassCode == 0
        assert defaultSystemMetadataError.eventType == "systemMetadataError"
        assert defaultSystemMetadataError.event == "system metadata error"
        assert defaultSystemMetadataError.eventCode == 500
        assert defaultSystemMetadataError.eventLevel == 2
        assert defaultSystemMetadataError.classType == "SystemMetadataError"
        assert defaultSystemMetadataError.className == "SystemMetadataError"
        assert defaultSystemMetadataError.isConform == True

        with self.assertRaises(SystemMetadataError):
            raise defaultSystemMetadataError
        with self.assertRaises(SystemError):
            raise defaultSystemMetadataError
        with self.assertRaises(SystemEvent):
            raise defaultSystemMetadataError
        with self.assertRaises(ClassMetadataError):
            raise defaultSystemMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemMetadataError
        with self.assertRaises(ClassError):
            raise defaultSystemMetadataError
        with self.assertRaises(ClassEvent):
            raise defaultSystemMetadataError
        with self.assertRaises(Error):
            raise defaultSystemMetadataError
        with self.assertRaises(Event):
            raise defaultSystemMetadataError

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
                SystemMetadataError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemMetadataError.to_dict()
        createdSystemMetadataError = SystemMetadataError.__init_from_dict__(validDict)
        assert isinstance(createdSystemMetadataError, SystemMetadataError)
        assert createdSystemMetadataError == self.systemMetadataError
        assert createdSystemMetadataError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemMetadataError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemMetadataError = SystemMetadataError.__init_from_json__(self.systemMetadataError.to_json())
        assert isinstance(createdSystemMetadataError, SystemMetadataError)
        assert createdSystemMetadataError == self.systemMetadataError

        with self.assertRaises(TypeError):
            SystemMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemMetadataError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemMetadataError = SystemMetadataError.__init_from_bytes__(self.systemMetadataError.to_bytes())
        assert isinstance(createdSystemMetadataError, SystemMetadataError)
        assert createdSystemMetadataError == self.systemMetadataError

        with self.assertRaises(TypeError):
            SystemMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemMetadataError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemMetadataError, attributeName, newValue)
            assert getattr(self.systemMetadataError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemMetadataError, attributeName, badValue)
            assert getattr(self.systemMetadataError, attributeName) == newValue

            self.systemMetadataError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemMetadataError, attributeName, newValue)
            self.systemMetadataError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemMetadataError.check_attributes_conformity() == True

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
            value = getattr(self.systemMetadataError, attributeName)
            setattr(self.systemMetadataError, f"_{attributeName}", badValue)
            assert getattr(self.systemMetadataError, f"check_{attributeName}_conformity")() == False
            assert self.systemMetadataError.check_attributes_conformity() == False
            assert self.systemMetadataError.isConform == False
            assert str(self.systemMetadataError) == NOT_CONFORM_TEXT

            setattr(self.systemMetadataError, f"_{attributeName}", value)
            assert getattr(self.systemMetadataError, f"check_{attributeName}_conformity")() == True
            assert self.systemMetadataError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemMetadataError.set_target_from_instance(source) == True
        assert self.systemMetadataError.targetId == 55
        assert self.systemMetadataError.targetClassUuid == source.uuid
        assert self.systemMetadataError.targetClassName == source.className
        assert self.systemMetadataError.targetClassId == 12
        assert self.systemMetadataError.targetClassCode == 0x120
        assert self.systemMetadataError.targetSystemName == source.systemName
        assert self.systemMetadataError.targetSystemMachine == source.systemMachine
        assert self.systemMetadataError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemMetadataError.set_target_from_instance(badSource) == False
        assert self.systemMetadataError.targetId == 55

        source._systemName = 123
        assert self.systemMetadataError.set_target_from_instance(source) == False

        self.systemMetadataError.lock()
        assert self.systemMetadataError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemMetadataError.set_target_from_system(source) == True
        assert self.systemMetadataError.targetId == 55
        assert self.systemMetadataError.targetClassUuid == source.uuid
        assert self.systemMetadataError.targetClassName == source.className
        assert self.systemMetadataError.targetClassId == 12
        assert self.systemMetadataError.targetClassCode == 0x120
        assert self.systemMetadataError.targetSystemName == source.systemName
        assert self.systemMetadataError.targetSystemMachine == source.systemMachine
        assert self.systemMetadataError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemMetadataError.set_target_from_system(badSource) == False
        assert self.systemMetadataError.targetId == 55

        source._systemName = 123
        assert self.systemMetadataError.set_target_from_system(source) == False

        self.systemMetadataError.lock()
        assert self.systemMetadataError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemMetadataError.update({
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
        assert self.systemMetadataError.metadataField == "tags"
        assert self.systemMetadataError.modifiedKeys == ["tags"]
        assert self.systemMetadataError.targetSystemName == "new-computer"
        assert self.systemMetadataError.targetSystemMachine == "arm64"
        assert self.systemMetadataError.targetSystemComponentCount == 5
        assert self.systemMetadataError.targetId == 43
        assert self.systemMetadataError.targetClassUuid == "new-target-uuid"
        assert self.systemMetadataError.targetClassName == "NewTarget"
        assert self.systemMetadataError.targetClassId == 11
        assert self.systemMetadataError.targetClassCode == 257
        assert self.systemMetadataError.description == "updated"

        assert self.systemMetadataError.update({"unknownKey": 1}) == False
        assert self.systemMetadataError.update("not_a_dict") == False
        assert self.systemMetadataError.update({"readOnly": True}) == True
        assert self.systemMetadataError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemMetadataError.to_dict()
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
        assert data["checksum"] == self.systemMetadataError.checksum
        assert "checksum" not in self.systemMetadataError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemMetadataError(readOnly=False)
        assert target.from_dict(self.systemMetadataError.to_dict()) == True
        assert target == self.systemMetadataError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemMetadataError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemMetadataError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemMetadataError)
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
        assert self.systemMetadataError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemMetadataError.uuid == "restored-uuid"
        assert self.systemMetadataError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemMetadataError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemMetadataError.checksum
        assert self.systemMetadataError.restore_identity({}) == False
        assert self.systemMetadataError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemMetadataError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemMetadataError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemMetadataError.clone()
            assert clone.uuid != self.systemMetadataError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemMetadataError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemMetadataError = self.build_systemMetadataError(readOnly=True)
        assert lockedSystemMetadataError.unlock() == True
        assert lockedSystemMetadataError.instanceVersion == 2
        assert lockedSystemMetadataError.unlock() == False
        assert lockedSystemMetadataError.instanceVersion == 2
