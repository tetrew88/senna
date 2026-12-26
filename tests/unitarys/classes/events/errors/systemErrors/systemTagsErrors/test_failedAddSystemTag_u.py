"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedAddSystemTag import *

class Test_failedAddSystemTag_u(unittest.TestCase):
    """
        testing class of the FailedAddSystemTag

            attribute:
                failedAddSystemTag: class to test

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

    def build_failedAddSystemTag(self, readOnly: bool = False):
        return FailedAddSystemTag(
            id=1,
            targetTag="office",
            tagAction="added",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedAddSystemTag",
            event="failed add system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemTag",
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
            self.failedAddSystemTag = self.build_failedAddSystemTag()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddSystemTag, FailedAddSystemTag)
        assert isinstance(self.failedAddSystemTag, SystemTagsError)
        assert isinstance(self.failedAddSystemTag, SystemError)
        assert isinstance(self.failedAddSystemTag, SystemEvent)
        assert isinstance(self.failedAddSystemTag, ClassTagsError)
        assert isinstance(self.failedAddSystemTag, ClassTagsEvent)
        assert isinstance(self.failedAddSystemTag, ClassError)
        assert isinstance(self.failedAddSystemTag, ClassEvent)
        assert isinstance(self.failedAddSystemTag, Error)
        assert isinstance(self.failedAddSystemTag, Event)
        assert isinstance(self.failedAddSystemTag, MainClass)
        assert isinstance(self.failedAddSystemTag, Exception)

        assert self.failedAddSystemTag.id == 1
        assert self.failedAddSystemTag.targetTag == "office"
        assert self.failedAddSystemTag.tagAction == "added"
        assert self.failedAddSystemTag.targetSystemName == "office-computer"
        assert self.failedAddSystemTag.targetSystemMachine == "AMD64"
        assert self.failedAddSystemTag.targetSystemComponentCount == 4
        assert self.failedAddSystemTag.targetId == 42
        assert self.failedAddSystemTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddSystemTag.targetClassName == "TestTarget"
        assert self.failedAddSystemTag.targetClassId == 10
        assert self.failedAddSystemTag.targetClassCode == 256
        assert self.failedAddSystemTag.eventType == "failedAddSystemTag"
        assert self.failedAddSystemTag.event == "failed add system tag"
        assert self.failedAddSystemTag.classType == "FailedAddSystemTag"
        assert self.failedAddSystemTag.className == "FailedAddSystemTag"
        assert self.failedAddSystemTag.isConform == True

    def test_creation(self):
        defaultFailedAddSystemTag = FailedAddSystemTag()
        assert defaultFailedAddSystemTag.id == 0
        assert defaultFailedAddSystemTag.readOnly == True
        assert defaultFailedAddSystemTag.targetTag == ""
        assert defaultFailedAddSystemTag.tagAction == "add"
        assert defaultFailedAddSystemTag.targetSystemName == ""
        assert defaultFailedAddSystemTag.targetSystemMachine == ""
        assert defaultFailedAddSystemTag.targetSystemComponentCount == 0
        assert defaultFailedAddSystemTag.targetId == 0
        assert defaultFailedAddSystemTag.targetClassUuid == ""
        assert defaultFailedAddSystemTag.targetClassName == ""
        assert defaultFailedAddSystemTag.targetClassId == 0
        assert defaultFailedAddSystemTag.targetClassCode == 0
        assert defaultFailedAddSystemTag.eventType == "systemTagsError"
        assert defaultFailedAddSystemTag.event == "failed add system tag"
        assert defaultFailedAddSystemTag.eventCode == 500
        assert defaultFailedAddSystemTag.eventLevel == 2
        assert defaultFailedAddSystemTag.classType == "FailedAddSystemTag"
        assert defaultFailedAddSystemTag.className == "FailedAddSystemTag"
        assert defaultFailedAddSystemTag.isConform == True

        with self.assertRaises(FailedAddSystemTag):
            raise defaultFailedAddSystemTag
        with self.assertRaises(SystemTagsError):
            raise defaultFailedAddSystemTag
        with self.assertRaises(SystemError):
            raise defaultFailedAddSystemTag
        with self.assertRaises(SystemEvent):
            raise defaultFailedAddSystemTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddSystemTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddSystemTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddSystemTag
        with self.assertRaises(Error):
            raise defaultFailedAddSystemTag
        with self.assertRaises(Event):
            raise defaultFailedAddSystemTag

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                FailedAddSystemTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddSystemTag.to_dict()
        createdFailedAddSystemTag = FailedAddSystemTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddSystemTag, FailedAddSystemTag)
        assert createdFailedAddSystemTag == self.failedAddSystemTag
        assert createdFailedAddSystemTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddSystemTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddSystemTag = FailedAddSystemTag.__init_from_json__(self.failedAddSystemTag.to_json())
        assert isinstance(createdFailedAddSystemTag, FailedAddSystemTag)
        assert createdFailedAddSystemTag == self.failedAddSystemTag

        with self.assertRaises(TypeError):
            FailedAddSystemTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddSystemTag = FailedAddSystemTag.__init_from_bytes__(self.failedAddSystemTag.to_bytes())
        assert isinstance(createdFailedAddSystemTag, FailedAddSystemTag)
        assert createdFailedAddSystemTag == self.failedAddSystemTag

        with self.assertRaises(TypeError):
            FailedAddSystemTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedAddSystemTag, attributeName, newValue)
            assert getattr(self.failedAddSystemTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddSystemTag, attributeName, badValue)
            assert getattr(self.failedAddSystemTag, attributeName) == newValue

            self.failedAddSystemTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddSystemTag, attributeName, newValue)
            self.failedAddSystemTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddSystemTag.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedAddSystemTag, attributeName)
            setattr(self.failedAddSystemTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddSystemTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddSystemTag.check_attributes_conformity() == False
            assert self.failedAddSystemTag.isConform == False
            assert str(self.failedAddSystemTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddSystemTag, f"_{attributeName}", value)
            assert getattr(self.failedAddSystemTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddSystemTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddSystemTag.set_target_from_instance(source) == True
        assert self.failedAddSystemTag.targetId == 55
        assert self.failedAddSystemTag.targetClassUuid == source.uuid
        assert self.failedAddSystemTag.targetClassName == source.className
        assert self.failedAddSystemTag.targetClassId == 12
        assert self.failedAddSystemTag.targetClassCode == 0x120
        assert self.failedAddSystemTag.targetSystemName == source.systemName
        assert self.failedAddSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemTag.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedAddSystemTag.set_target_from_instance(badSource) == False
        assert self.failedAddSystemTag.targetId == 55

        source._systemName = 123
        assert self.failedAddSystemTag.set_target_from_instance(source) == False

        self.failedAddSystemTag.lock()
        assert self.failedAddSystemTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedAddSystemTag.set_target_from_system(source) == True
        assert self.failedAddSystemTag.targetId == 55
        assert self.failedAddSystemTag.targetClassUuid == source.uuid
        assert self.failedAddSystemTag.targetClassName == source.className
        assert self.failedAddSystemTag.targetClassId == 12
        assert self.failedAddSystemTag.targetClassCode == 0x120
        assert self.failedAddSystemTag.targetSystemName == source.systemName
        assert self.failedAddSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemTag.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedAddSystemTag.set_target_from_system(badSource) == False
        assert self.failedAddSystemTag.targetId == 55

        source._systemName = 123
        assert self.failedAddSystemTag.set_target_from_system(source) == False

        self.failedAddSystemTag.lock()
        assert self.failedAddSystemTag.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddSystemTag.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.failedAddSystemTag.targetTag == "home"
        assert self.failedAddSystemTag.tagAction == "removed"
        assert self.failedAddSystemTag.targetSystemName == "new-computer"
        assert self.failedAddSystemTag.targetSystemMachine == "arm64"
        assert self.failedAddSystemTag.targetSystemComponentCount == 5
        assert self.failedAddSystemTag.targetId == 43
        assert self.failedAddSystemTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddSystemTag.targetClassName == "NewTarget"
        assert self.failedAddSystemTag.targetClassId == 11
        assert self.failedAddSystemTag.targetClassCode == 257
        assert self.failedAddSystemTag.description == "updated"

        assert self.failedAddSystemTag.update({"unknownKey": 1}) == False
        assert self.failedAddSystemTag.update("not_a_dict") == False
        assert self.failedAddSystemTag.update({"readOnly": True}) == True
        assert self.failedAddSystemTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddSystemTag.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedAddSystemTag.checksum
        assert "checksum" not in self.failedAddSystemTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddSystemTag(readOnly=False)
        assert target.from_dict(self.failedAddSystemTag.to_dict()) == True
        assert target == self.failedAddSystemTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddSystemTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddSystemTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddSystemTag)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.failedAddSystemTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddSystemTag.uuid == "restored-uuid"
        assert self.failedAddSystemTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddSystemTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddSystemTag.checksum
        assert self.failedAddSystemTag.restore_identity({}) == False
        assert self.failedAddSystemTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddSystemTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddSystemTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddSystemTag.clone()
            assert clone.uuid != self.failedAddSystemTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddSystemTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddSystemTag = self.build_failedAddSystemTag(readOnly=True)
        assert lockedFailedAddSystemTag.unlock() == True
        assert lockedFailedAddSystemTag.instanceVersion == 2
        assert lockedFailedAddSystemTag.unlock() == False
        assert lockedFailedAddSystemTag.instanceVersion == 2
