"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemIdentity import *

class Test_failedUpdateSystemIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemIdentity

            attribute:
                failedUpdateSystemIdentity: class to test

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

    def build_failedUpdateSystemIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemIdentity(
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
            eventType="failedUpdateSystemIdentity",
            event="failed update system identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemIdentity",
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
            self.failedUpdateSystemIdentity = self.build_failedUpdateSystemIdentity()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemIdentity, FailedUpdateSystemIdentity)
        assert isinstance(self.failedUpdateSystemIdentity, SystemMetadataError)
        assert isinstance(self.failedUpdateSystemIdentity, SystemError)
        assert isinstance(self.failedUpdateSystemIdentity, SystemEvent)
        assert isinstance(self.failedUpdateSystemIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemIdentity, ClassError)
        assert isinstance(self.failedUpdateSystemIdentity, ClassEvent)
        assert isinstance(self.failedUpdateSystemIdentity, Error)
        assert isinstance(self.failedUpdateSystemIdentity, Event)
        assert isinstance(self.failedUpdateSystemIdentity, MainClass)
        assert isinstance(self.failedUpdateSystemIdentity, Exception)

        assert self.failedUpdateSystemIdentity.id == 1
        assert self.failedUpdateSystemIdentity.metadataField == "description"
        assert self.failedUpdateSystemIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateSystemIdentity.targetSystemName == "office-computer"
        assert self.failedUpdateSystemIdentity.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemIdentity.targetSystemComponentCount == 4
        assert self.failedUpdateSystemIdentity.targetId == 42
        assert self.failedUpdateSystemIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateSystemIdentity.targetClassId == 10
        assert self.failedUpdateSystemIdentity.targetClassCode == 256
        assert self.failedUpdateSystemIdentity.eventType == "failedUpdateSystemIdentity"
        assert self.failedUpdateSystemIdentity.event == "failed update system identity"
        assert self.failedUpdateSystemIdentity.classType == "FailedUpdateSystemIdentity"
        assert self.failedUpdateSystemIdentity.className == "FailedUpdateSystemIdentity"
        assert self.failedUpdateSystemIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemIdentity = FailedUpdateSystemIdentity()
        assert defaultFailedUpdateSystemIdentity.id == 0
        assert defaultFailedUpdateSystemIdentity.readOnly == True
        assert defaultFailedUpdateSystemIdentity.metadataField == "identity"
        assert defaultFailedUpdateSystemIdentity.modifiedKeys == []
        assert defaultFailedUpdateSystemIdentity.targetSystemName == ""
        assert defaultFailedUpdateSystemIdentity.targetSystemMachine == ""
        assert defaultFailedUpdateSystemIdentity.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemIdentity.targetId == 0
        assert defaultFailedUpdateSystemIdentity.targetClassUuid == ""
        assert defaultFailedUpdateSystemIdentity.targetClassName == ""
        assert defaultFailedUpdateSystemIdentity.targetClassId == 0
        assert defaultFailedUpdateSystemIdentity.targetClassCode == 0
        assert defaultFailedUpdateSystemIdentity.eventType == "systemMetadataError"
        assert defaultFailedUpdateSystemIdentity.event == "failed update system identity"
        assert defaultFailedUpdateSystemIdentity.eventCode == 500
        assert defaultFailedUpdateSystemIdentity.eventLevel == 2
        assert defaultFailedUpdateSystemIdentity.classType == "FailedUpdateSystemIdentity"
        assert defaultFailedUpdateSystemIdentity.className == "FailedUpdateSystemIdentity"
        assert defaultFailedUpdateSystemIdentity.isConform == True

        with self.assertRaises(FailedUpdateSystemIdentity):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemIdentity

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
                FailedUpdateSystemIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemIdentity.to_dict()
        createdFailedUpdateSystemIdentity = FailedUpdateSystemIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemIdentity, FailedUpdateSystemIdentity)
        assert createdFailedUpdateSystemIdentity == self.failedUpdateSystemIdentity
        assert createdFailedUpdateSystemIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemIdentity = FailedUpdateSystemIdentity.__init_from_json__(self.failedUpdateSystemIdentity.to_json())
        assert isinstance(createdFailedUpdateSystemIdentity, FailedUpdateSystemIdentity)
        assert createdFailedUpdateSystemIdentity == self.failedUpdateSystemIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemIdentity = FailedUpdateSystemIdentity.__init_from_bytes__(self.failedUpdateSystemIdentity.to_bytes())
        assert isinstance(createdFailedUpdateSystemIdentity, FailedUpdateSystemIdentity)
        assert createdFailedUpdateSystemIdentity == self.failedUpdateSystemIdentity

        with self.assertRaises(TypeError):
            FailedUpdateSystemIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateSystemIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateSystemIdentity, attributeName) == newValue

            self.failedUpdateSystemIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemIdentity, attributeName, newValue)
            self.failedUpdateSystemIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemIdentity.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemIdentity, attributeName)
            setattr(self.failedUpdateSystemIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemIdentity.check_attributes_conformity() == False
            assert self.failedUpdateSystemIdentity.isConform == False
            assert str(self.failedUpdateSystemIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateSystemIdentity.targetId == 55
        assert self.failedUpdateSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemIdentity.targetClassName == source.className
        assert self.failedUpdateSystemIdentity.targetClassId == 12
        assert self.failedUpdateSystemIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemIdentity.targetSystemName == source.systemName
        assert self.failedUpdateSystemIdentity.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemIdentity.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemIdentity.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemIdentity.set_target_from_instance(source) == False

        self.failedUpdateSystemIdentity.lock()
        assert self.failedUpdateSystemIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemIdentity.set_target_from_system(source) == True
        assert self.failedUpdateSystemIdentity.targetId == 55
        assert self.failedUpdateSystemIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateSystemIdentity.targetClassName == source.className
        assert self.failedUpdateSystemIdentity.targetClassId == 12
        assert self.failedUpdateSystemIdentity.targetClassCode == 0x120
        assert self.failedUpdateSystemIdentity.targetSystemName == source.systemName
        assert self.failedUpdateSystemIdentity.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemIdentity.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemIdentity.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemIdentity.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemIdentity.set_target_from_system(source) == False

        self.failedUpdateSystemIdentity.lock()
        assert self.failedUpdateSystemIdentity.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemIdentity.update({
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
        assert self.failedUpdateSystemIdentity.metadataField == "tags"
        assert self.failedUpdateSystemIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemIdentity.targetSystemName == "new-computer"
        assert self.failedUpdateSystemIdentity.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemIdentity.targetSystemComponentCount == 5
        assert self.failedUpdateSystemIdentity.targetId == 43
        assert self.failedUpdateSystemIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateSystemIdentity.targetClassId == 11
        assert self.failedUpdateSystemIdentity.targetClassCode == 257
        assert self.failedUpdateSystemIdentity.description == "updated"

        assert self.failedUpdateSystemIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemIdentity.update("not_a_dict") == False
        assert self.failedUpdateSystemIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateSystemIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemIdentity.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemIdentity.checksum
        assert "checksum" not in self.failedUpdateSystemIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemIdentity.to_dict()) == True
        assert target == self.failedUpdateSystemIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemIdentity)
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
        assert self.failedUpdateSystemIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemIdentity.uuid == "restored-uuid"
        assert self.failedUpdateSystemIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemIdentity.checksum
        assert self.failedUpdateSystemIdentity.restore_identity({}) == False
        assert self.failedUpdateSystemIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemIdentity.clone()
            assert clone.uuid != self.failedUpdateSystemIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemIdentity = self.build_failedUpdateSystemIdentity(readOnly=True)
        assert lockedFailedUpdateSystemIdentity.unlock() == True
        assert lockedFailedUpdateSystemIdentity.instanceVersion == 2
        assert lockedFailedUpdateSystemIdentity.unlock() == False
        assert lockedFailedUpdateSystemIdentity.instanceVersion == 2
