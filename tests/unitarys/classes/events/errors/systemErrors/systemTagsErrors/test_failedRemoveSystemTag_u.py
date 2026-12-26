"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedRemoveSystemTag import *

class Test_failedRemoveSystemTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveSystemTag

            attribute:
                failedRemoveSystemTag: class to test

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

    def build_failedRemoveSystemTag(self, readOnly: bool = False):
        return FailedRemoveSystemTag(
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
            eventType="failedRemoveSystemTag",
            event="failed remove system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemTag",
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
            self.failedRemoveSystemTag = self.build_failedRemoveSystemTag()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveSystemTag, FailedRemoveSystemTag)
        assert isinstance(self.failedRemoveSystemTag, SystemTagsError)
        assert isinstance(self.failedRemoveSystemTag, SystemError)
        assert isinstance(self.failedRemoveSystemTag, SystemEvent)
        assert isinstance(self.failedRemoveSystemTag, ClassTagsError)
        assert isinstance(self.failedRemoveSystemTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveSystemTag, ClassError)
        assert isinstance(self.failedRemoveSystemTag, ClassEvent)
        assert isinstance(self.failedRemoveSystemTag, Error)
        assert isinstance(self.failedRemoveSystemTag, Event)
        assert isinstance(self.failedRemoveSystemTag, MainClass)
        assert isinstance(self.failedRemoveSystemTag, Exception)

        assert self.failedRemoveSystemTag.id == 1
        assert self.failedRemoveSystemTag.targetTag == "office"
        assert self.failedRemoveSystemTag.tagAction == "added"
        assert self.failedRemoveSystemTag.targetSystemName == "office-computer"
        assert self.failedRemoveSystemTag.targetSystemMachine == "AMD64"
        assert self.failedRemoveSystemTag.targetSystemComponentCount == 4
        assert self.failedRemoveSystemTag.targetId == 42
        assert self.failedRemoveSystemTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveSystemTag.targetClassName == "TestTarget"
        assert self.failedRemoveSystemTag.targetClassId == 10
        assert self.failedRemoveSystemTag.targetClassCode == 256
        assert self.failedRemoveSystemTag.eventType == "failedRemoveSystemTag"
        assert self.failedRemoveSystemTag.event == "failed remove system tag"
        assert self.failedRemoveSystemTag.classType == "FailedRemoveSystemTag"
        assert self.failedRemoveSystemTag.className == "FailedRemoveSystemTag"
        assert self.failedRemoveSystemTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveSystemTag = FailedRemoveSystemTag()
        assert defaultFailedRemoveSystemTag.id == 0
        assert defaultFailedRemoveSystemTag.readOnly == True
        assert defaultFailedRemoveSystemTag.targetTag == ""
        assert defaultFailedRemoveSystemTag.tagAction == "remove"
        assert defaultFailedRemoveSystemTag.targetSystemName == ""
        assert defaultFailedRemoveSystemTag.targetSystemMachine == ""
        assert defaultFailedRemoveSystemTag.targetSystemComponentCount == 0
        assert defaultFailedRemoveSystemTag.targetId == 0
        assert defaultFailedRemoveSystemTag.targetClassUuid == ""
        assert defaultFailedRemoveSystemTag.targetClassName == ""
        assert defaultFailedRemoveSystemTag.targetClassId == 0
        assert defaultFailedRemoveSystemTag.targetClassCode == 0
        assert defaultFailedRemoveSystemTag.eventType == "systemTagsError"
        assert defaultFailedRemoveSystemTag.event == "failed remove system tag"
        assert defaultFailedRemoveSystemTag.eventCode == 500
        assert defaultFailedRemoveSystemTag.eventLevel == 2
        assert defaultFailedRemoveSystemTag.classType == "FailedRemoveSystemTag"
        assert defaultFailedRemoveSystemTag.className == "FailedRemoveSystemTag"
        assert defaultFailedRemoveSystemTag.isConform == True

        with self.assertRaises(FailedRemoveSystemTag):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(SystemTagsError):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(SystemError):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(SystemEvent):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveSystemTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveSystemTag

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
                FailedRemoveSystemTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveSystemTag.to_dict()
        createdFailedRemoveSystemTag = FailedRemoveSystemTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveSystemTag, FailedRemoveSystemTag)
        assert createdFailedRemoveSystemTag == self.failedRemoveSystemTag
        assert createdFailedRemoveSystemTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveSystemTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveSystemTag = FailedRemoveSystemTag.__init_from_json__(self.failedRemoveSystemTag.to_json())
        assert isinstance(createdFailedRemoveSystemTag, FailedRemoveSystemTag)
        assert createdFailedRemoveSystemTag == self.failedRemoveSystemTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveSystemTag = FailedRemoveSystemTag.__init_from_bytes__(self.failedRemoveSystemTag.to_bytes())
        assert isinstance(createdFailedRemoveSystemTag, FailedRemoveSystemTag)
        assert createdFailedRemoveSystemTag == self.failedRemoveSystemTag

        with self.assertRaises(TypeError):
            FailedRemoveSystemTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRemoveSystemTag, attributeName, newValue)
            assert getattr(self.failedRemoveSystemTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveSystemTag, attributeName, badValue)
            assert getattr(self.failedRemoveSystemTag, attributeName) == newValue

            self.failedRemoveSystemTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveSystemTag, attributeName, newValue)
            self.failedRemoveSystemTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveSystemTag.check_attributes_conformity() == True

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
            value = getattr(self.failedRemoveSystemTag, attributeName)
            setattr(self.failedRemoveSystemTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveSystemTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveSystemTag.check_attributes_conformity() == False
            assert self.failedRemoveSystemTag.isConform == False
            assert str(self.failedRemoveSystemTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveSystemTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveSystemTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveSystemTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveSystemTag.set_target_from_instance(source) == True
        assert self.failedRemoveSystemTag.targetId == 55
        assert self.failedRemoveSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemTag.targetClassName == source.className
        assert self.failedRemoveSystemTag.targetClassId == 12
        assert self.failedRemoveSystemTag.targetClassCode == 0x120
        assert self.failedRemoveSystemTag.targetSystemName == source.systemName
        assert self.failedRemoveSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemTag.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRemoveSystemTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveSystemTag.targetId == 55

        source._systemName = 123
        assert self.failedRemoveSystemTag.set_target_from_instance(source) == False

        self.failedRemoveSystemTag.lock()
        assert self.failedRemoveSystemTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedRemoveSystemTag.set_target_from_system(source) == True
        assert self.failedRemoveSystemTag.targetId == 55
        assert self.failedRemoveSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemTag.targetClassName == source.className
        assert self.failedRemoveSystemTag.targetClassId == 12
        assert self.failedRemoveSystemTag.targetClassCode == 0x120
        assert self.failedRemoveSystemTag.targetSystemName == source.systemName
        assert self.failedRemoveSystemTag.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemTag.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRemoveSystemTag.set_target_from_system(badSource) == False
        assert self.failedRemoveSystemTag.targetId == 55

        source._systemName = 123
        assert self.failedRemoveSystemTag.set_target_from_system(source) == False

        self.failedRemoveSystemTag.lock()
        assert self.failedRemoveSystemTag.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveSystemTag.update({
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
        assert self.failedRemoveSystemTag.targetTag == "home"
        assert self.failedRemoveSystemTag.tagAction == "removed"
        assert self.failedRemoveSystemTag.targetSystemName == "new-computer"
        assert self.failedRemoveSystemTag.targetSystemMachine == "arm64"
        assert self.failedRemoveSystemTag.targetSystemComponentCount == 5
        assert self.failedRemoveSystemTag.targetId == 43
        assert self.failedRemoveSystemTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveSystemTag.targetClassName == "NewTarget"
        assert self.failedRemoveSystemTag.targetClassId == 11
        assert self.failedRemoveSystemTag.targetClassCode == 257
        assert self.failedRemoveSystemTag.description == "updated"

        assert self.failedRemoveSystemTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveSystemTag.update("not_a_dict") == False
        assert self.failedRemoveSystemTag.update({"readOnly": True}) == True
        assert self.failedRemoveSystemTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveSystemTag.to_dict()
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
        assert data["checksum"] == self.failedRemoveSystemTag.checksum
        assert "checksum" not in self.failedRemoveSystemTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveSystemTag(readOnly=False)
        assert target.from_dict(self.failedRemoveSystemTag.to_dict()) == True
        assert target == self.failedRemoveSystemTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveSystemTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveSystemTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveSystemTag)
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
        assert self.failedRemoveSystemTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveSystemTag.uuid == "restored-uuid"
        assert self.failedRemoveSystemTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveSystemTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveSystemTag.checksum
        assert self.failedRemoveSystemTag.restore_identity({}) == False
        assert self.failedRemoveSystemTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveSystemTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveSystemTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveSystemTag.clone()
            assert clone.uuid != self.failedRemoveSystemTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveSystemTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveSystemTag = self.build_failedRemoveSystemTag(readOnly=True)
        assert lockedFailedRemoveSystemTag.unlock() == True
        assert lockedFailedRemoveSystemTag.instanceVersion == 2
        assert lockedFailedRemoveSystemTag.unlock() == False
        assert lockedFailedRemoveSystemTag.instanceVersion == 2
