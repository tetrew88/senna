"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemDescription import *

class Test_failedUpdateSystemDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemDescription

            attribute:
                failedUpdateSystemDescription: class to test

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

    def build_failedUpdateSystemDescription(self, readOnly: bool = False):
        return FailedUpdateSystemDescription(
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
            eventType="failedUpdateSystemDescription",
            event="failed update system description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemDescription",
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
            self.failedUpdateSystemDescription = self.build_failedUpdateSystemDescription()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemDescription, FailedUpdateSystemDescription)
        assert isinstance(self.failedUpdateSystemDescription, SystemMetadataError)
        assert isinstance(self.failedUpdateSystemDescription, SystemError)
        assert isinstance(self.failedUpdateSystemDescription, SystemEvent)
        assert isinstance(self.failedUpdateSystemDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemDescription, ClassError)
        assert isinstance(self.failedUpdateSystemDescription, ClassEvent)
        assert isinstance(self.failedUpdateSystemDescription, Error)
        assert isinstance(self.failedUpdateSystemDescription, Event)
        assert isinstance(self.failedUpdateSystemDescription, MainClass)
        assert isinstance(self.failedUpdateSystemDescription, Exception)

        assert self.failedUpdateSystemDescription.id == 1
        assert self.failedUpdateSystemDescription.metadataField == "description"
        assert self.failedUpdateSystemDescription.modifiedKeys == ["description"]
        assert self.failedUpdateSystemDescription.targetSystemName == "office-computer"
        assert self.failedUpdateSystemDescription.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemDescription.targetSystemComponentCount == 4
        assert self.failedUpdateSystemDescription.targetId == 42
        assert self.failedUpdateSystemDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemDescription.targetClassName == "TestTarget"
        assert self.failedUpdateSystemDescription.targetClassId == 10
        assert self.failedUpdateSystemDescription.targetClassCode == 256
        assert self.failedUpdateSystemDescription.eventType == "failedUpdateSystemDescription"
        assert self.failedUpdateSystemDescription.event == "failed update system description"
        assert self.failedUpdateSystemDescription.classType == "FailedUpdateSystemDescription"
        assert self.failedUpdateSystemDescription.className == "FailedUpdateSystemDescription"
        assert self.failedUpdateSystemDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemDescription = FailedUpdateSystemDescription()
        assert defaultFailedUpdateSystemDescription.id == 0
        assert defaultFailedUpdateSystemDescription.readOnly == True
        assert defaultFailedUpdateSystemDescription.metadataField == "description"
        assert defaultFailedUpdateSystemDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateSystemDescription.targetSystemName == ""
        assert defaultFailedUpdateSystemDescription.targetSystemMachine == ""
        assert defaultFailedUpdateSystemDescription.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemDescription.targetId == 0
        assert defaultFailedUpdateSystemDescription.targetClassUuid == ""
        assert defaultFailedUpdateSystemDescription.targetClassName == ""
        assert defaultFailedUpdateSystemDescription.targetClassId == 0
        assert defaultFailedUpdateSystemDescription.targetClassCode == 0
        assert defaultFailedUpdateSystemDescription.eventType == "systemMetadataError"
        assert defaultFailedUpdateSystemDescription.event == "failed update system description"
        assert defaultFailedUpdateSystemDescription.eventCode == 500
        assert defaultFailedUpdateSystemDescription.eventLevel == 2
        assert defaultFailedUpdateSystemDescription.classType == "FailedUpdateSystemDescription"
        assert defaultFailedUpdateSystemDescription.className == "FailedUpdateSystemDescription"
        assert defaultFailedUpdateSystemDescription.isConform == True

        with self.assertRaises(FailedUpdateSystemDescription):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemDescription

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
                FailedUpdateSystemDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemDescription.to_dict()
        createdFailedUpdateSystemDescription = FailedUpdateSystemDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemDescription, FailedUpdateSystemDescription)
        assert createdFailedUpdateSystemDescription == self.failedUpdateSystemDescription
        assert createdFailedUpdateSystemDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemDescription = FailedUpdateSystemDescription.__init_from_json__(self.failedUpdateSystemDescription.to_json())
        assert isinstance(createdFailedUpdateSystemDescription, FailedUpdateSystemDescription)
        assert createdFailedUpdateSystemDescription == self.failedUpdateSystemDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemDescription = FailedUpdateSystemDescription.__init_from_bytes__(self.failedUpdateSystemDescription.to_bytes())
        assert isinstance(createdFailedUpdateSystemDescription, FailedUpdateSystemDescription)
        assert createdFailedUpdateSystemDescription == self.failedUpdateSystemDescription

        with self.assertRaises(TypeError):
            FailedUpdateSystemDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemDescription, attributeName, newValue)
            assert getattr(self.failedUpdateSystemDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemDescription, attributeName, badValue)
            assert getattr(self.failedUpdateSystemDescription, attributeName) == newValue

            self.failedUpdateSystemDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemDescription, attributeName, newValue)
            self.failedUpdateSystemDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemDescription.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemDescription, attributeName)
            setattr(self.failedUpdateSystemDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemDescription.check_attributes_conformity() == False
            assert self.failedUpdateSystemDescription.isConform == False
            assert str(self.failedUpdateSystemDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemDescription.set_target_from_instance(source) == True
        assert self.failedUpdateSystemDescription.targetId == 55
        assert self.failedUpdateSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemDescription.targetClassName == source.className
        assert self.failedUpdateSystemDescription.targetClassId == 12
        assert self.failedUpdateSystemDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemDescription.targetSystemName == source.systemName
        assert self.failedUpdateSystemDescription.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemDescription.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemDescription.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemDescription.set_target_from_instance(source) == False

        self.failedUpdateSystemDescription.lock()
        assert self.failedUpdateSystemDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemDescription.set_target_from_system(source) == True
        assert self.failedUpdateSystemDescription.targetId == 55
        assert self.failedUpdateSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateSystemDescription.targetClassName == source.className
        assert self.failedUpdateSystemDescription.targetClassId == 12
        assert self.failedUpdateSystemDescription.targetClassCode == 0x120
        assert self.failedUpdateSystemDescription.targetSystemName == source.systemName
        assert self.failedUpdateSystemDescription.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemDescription.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemDescription.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemDescription.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemDescription.set_target_from_system(source) == False

        self.failedUpdateSystemDescription.lock()
        assert self.failedUpdateSystemDescription.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemDescription.update({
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
        assert self.failedUpdateSystemDescription.metadataField == "tags"
        assert self.failedUpdateSystemDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemDescription.targetSystemName == "new-computer"
        assert self.failedUpdateSystemDescription.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemDescription.targetSystemComponentCount == 5
        assert self.failedUpdateSystemDescription.targetId == 43
        assert self.failedUpdateSystemDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemDescription.targetClassName == "NewTarget"
        assert self.failedUpdateSystemDescription.targetClassId == 11
        assert self.failedUpdateSystemDescription.targetClassCode == 257
        assert self.failedUpdateSystemDescription.description == "updated"

        assert self.failedUpdateSystemDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemDescription.update("not_a_dict") == False
        assert self.failedUpdateSystemDescription.update({"readOnly": True}) == True
        assert self.failedUpdateSystemDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemDescription.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemDescription.checksum
        assert "checksum" not in self.failedUpdateSystemDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemDescription.to_dict()) == True
        assert target == self.failedUpdateSystemDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemDescription)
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
        assert self.failedUpdateSystemDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemDescription.uuid == "restored-uuid"
        assert self.failedUpdateSystemDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemDescription.checksum
        assert self.failedUpdateSystemDescription.restore_identity({}) == False
        assert self.failedUpdateSystemDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemDescription.clone()
            assert clone.uuid != self.failedUpdateSystemDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemDescription = self.build_failedUpdateSystemDescription(readOnly=True)
        assert lockedFailedUpdateSystemDescription.unlock() == True
        assert lockedFailedUpdateSystemDescription.instanceVersion == 2
        assert lockedFailedUpdateSystemDescription.unlock() == False
        assert lockedFailedUpdateSystemDescription.instanceVersion == 2
