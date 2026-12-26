"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemSourceName import *

class Test_failedUpdateSystemSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemSourceName

            attribute:
                failedUpdateSystemSourceName: class to test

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

    def build_failedUpdateSystemSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemSourceName(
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
            eventType="failedUpdateSystemSourceName",
            event="failed update system source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemSourceName",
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
            self.failedUpdateSystemSourceName = self.build_failedUpdateSystemSourceName()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemSourceName, FailedUpdateSystemSourceName)
        assert isinstance(self.failedUpdateSystemSourceName, SystemMetadataError)
        assert isinstance(self.failedUpdateSystemSourceName, SystemError)
        assert isinstance(self.failedUpdateSystemSourceName, SystemEvent)
        assert isinstance(self.failedUpdateSystemSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemSourceName, ClassError)
        assert isinstance(self.failedUpdateSystemSourceName, ClassEvent)
        assert isinstance(self.failedUpdateSystemSourceName, Error)
        assert isinstance(self.failedUpdateSystemSourceName, Event)
        assert isinstance(self.failedUpdateSystemSourceName, MainClass)
        assert isinstance(self.failedUpdateSystemSourceName, Exception)

        assert self.failedUpdateSystemSourceName.id == 1
        assert self.failedUpdateSystemSourceName.metadataField == "description"
        assert self.failedUpdateSystemSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateSystemSourceName.targetSystemName == "office-computer"
        assert self.failedUpdateSystemSourceName.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemSourceName.targetSystemComponentCount == 4
        assert self.failedUpdateSystemSourceName.targetId == 42
        assert self.failedUpdateSystemSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateSystemSourceName.targetClassId == 10
        assert self.failedUpdateSystemSourceName.targetClassCode == 256
        assert self.failedUpdateSystemSourceName.eventType == "failedUpdateSystemSourceName"
        assert self.failedUpdateSystemSourceName.event == "failed update system source name"
        assert self.failedUpdateSystemSourceName.classType == "FailedUpdateSystemSourceName"
        assert self.failedUpdateSystemSourceName.className == "FailedUpdateSystemSourceName"
        assert self.failedUpdateSystemSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemSourceName = FailedUpdateSystemSourceName()
        assert defaultFailedUpdateSystemSourceName.id == 0
        assert defaultFailedUpdateSystemSourceName.readOnly == True
        assert defaultFailedUpdateSystemSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateSystemSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateSystemSourceName.targetSystemName == ""
        assert defaultFailedUpdateSystemSourceName.targetSystemMachine == ""
        assert defaultFailedUpdateSystemSourceName.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemSourceName.targetId == 0
        assert defaultFailedUpdateSystemSourceName.targetClassUuid == ""
        assert defaultFailedUpdateSystemSourceName.targetClassName == ""
        assert defaultFailedUpdateSystemSourceName.targetClassId == 0
        assert defaultFailedUpdateSystemSourceName.targetClassCode == 0
        assert defaultFailedUpdateSystemSourceName.eventType == "systemMetadataError"
        assert defaultFailedUpdateSystemSourceName.event == "failed update system source name"
        assert defaultFailedUpdateSystemSourceName.eventCode == 500
        assert defaultFailedUpdateSystemSourceName.eventLevel == 2
        assert defaultFailedUpdateSystemSourceName.classType == "FailedUpdateSystemSourceName"
        assert defaultFailedUpdateSystemSourceName.className == "FailedUpdateSystemSourceName"
        assert defaultFailedUpdateSystemSourceName.isConform == True

        with self.assertRaises(FailedUpdateSystemSourceName):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemSourceName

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
                FailedUpdateSystemSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemSourceName.to_dict()
        createdFailedUpdateSystemSourceName = FailedUpdateSystemSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemSourceName, FailedUpdateSystemSourceName)
        assert createdFailedUpdateSystemSourceName == self.failedUpdateSystemSourceName
        assert createdFailedUpdateSystemSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemSourceName = FailedUpdateSystemSourceName.__init_from_json__(self.failedUpdateSystemSourceName.to_json())
        assert isinstance(createdFailedUpdateSystemSourceName, FailedUpdateSystemSourceName)
        assert createdFailedUpdateSystemSourceName == self.failedUpdateSystemSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemSourceName = FailedUpdateSystemSourceName.__init_from_bytes__(self.failedUpdateSystemSourceName.to_bytes())
        assert isinstance(createdFailedUpdateSystemSourceName, FailedUpdateSystemSourceName)
        assert createdFailedUpdateSystemSourceName == self.failedUpdateSystemSourceName

        with self.assertRaises(TypeError):
            FailedUpdateSystemSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateSystemSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateSystemSourceName, attributeName) == newValue

            self.failedUpdateSystemSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemSourceName, attributeName, newValue)
            self.failedUpdateSystemSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemSourceName, attributeName)
            setattr(self.failedUpdateSystemSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemSourceName.check_attributes_conformity() == False
            assert self.failedUpdateSystemSourceName.isConform == False
            assert str(self.failedUpdateSystemSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateSystemSourceName.targetId == 55
        assert self.failedUpdateSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemSourceName.targetClassName == source.className
        assert self.failedUpdateSystemSourceName.targetClassId == 12
        assert self.failedUpdateSystemSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemSourceName.targetSystemName == source.systemName
        assert self.failedUpdateSystemSourceName.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemSourceName.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemSourceName.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemSourceName.set_target_from_instance(source) == False

        self.failedUpdateSystemSourceName.lock()
        assert self.failedUpdateSystemSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemSourceName.set_target_from_system(source) == True
        assert self.failedUpdateSystemSourceName.targetId == 55
        assert self.failedUpdateSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateSystemSourceName.targetClassName == source.className
        assert self.failedUpdateSystemSourceName.targetClassId == 12
        assert self.failedUpdateSystemSourceName.targetClassCode == 0x120
        assert self.failedUpdateSystemSourceName.targetSystemName == source.systemName
        assert self.failedUpdateSystemSourceName.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemSourceName.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemSourceName.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemSourceName.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemSourceName.set_target_from_system(source) == False

        self.failedUpdateSystemSourceName.lock()
        assert self.failedUpdateSystemSourceName.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemSourceName.update({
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
        assert self.failedUpdateSystemSourceName.metadataField == "tags"
        assert self.failedUpdateSystemSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemSourceName.targetSystemName == "new-computer"
        assert self.failedUpdateSystemSourceName.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemSourceName.targetSystemComponentCount == 5
        assert self.failedUpdateSystemSourceName.targetId == 43
        assert self.failedUpdateSystemSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateSystemSourceName.targetClassId == 11
        assert self.failedUpdateSystemSourceName.targetClassCode == 257
        assert self.failedUpdateSystemSourceName.description == "updated"

        assert self.failedUpdateSystemSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemSourceName.update("not_a_dict") == False
        assert self.failedUpdateSystemSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateSystemSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemSourceName.checksum
        assert "checksum" not in self.failedUpdateSystemSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemSourceName.to_dict()) == True
        assert target == self.failedUpdateSystemSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemSourceName)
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
        assert self.failedUpdateSystemSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemSourceName.uuid == "restored-uuid"
        assert self.failedUpdateSystemSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemSourceName.checksum
        assert self.failedUpdateSystemSourceName.restore_identity({}) == False
        assert self.failedUpdateSystemSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemSourceName.clone()
            assert clone.uuid != self.failedUpdateSystemSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemSourceName = self.build_failedUpdateSystemSourceName(readOnly=True)
        assert lockedFailedUpdateSystemSourceName.unlock() == True
        assert lockedFailedUpdateSystemSourceName.instanceVersion == 2
        assert lockedFailedUpdateSystemSourceName.unlock() == False
        assert lockedFailedUpdateSystemSourceName.instanceVersion == 2
