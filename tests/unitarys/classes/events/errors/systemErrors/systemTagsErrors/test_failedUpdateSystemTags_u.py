"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedUpdateSystemTags import *

class Test_failedUpdateSystemTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemTags

            attribute:
                failedUpdateSystemTags: class to test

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

    def build_failedUpdateSystemTags(self, readOnly: bool = False):
        return FailedUpdateSystemTags(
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
            eventType="failedUpdateSystemTags",
            event="failed update system tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemTags",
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
            self.failedUpdateSystemTags = self.build_failedUpdateSystemTags()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemTags, FailedUpdateSystemTags)
        assert isinstance(self.failedUpdateSystemTags, SystemTagsError)
        assert isinstance(self.failedUpdateSystemTags, SystemError)
        assert isinstance(self.failedUpdateSystemTags, SystemEvent)
        assert isinstance(self.failedUpdateSystemTags, ClassTagsError)
        assert isinstance(self.failedUpdateSystemTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateSystemTags, ClassError)
        assert isinstance(self.failedUpdateSystemTags, ClassEvent)
        assert isinstance(self.failedUpdateSystemTags, Error)
        assert isinstance(self.failedUpdateSystemTags, Event)
        assert isinstance(self.failedUpdateSystemTags, MainClass)
        assert isinstance(self.failedUpdateSystemTags, Exception)

        assert self.failedUpdateSystemTags.id == 1
        assert self.failedUpdateSystemTags.targetTag == "office"
        assert self.failedUpdateSystemTags.tagAction == "added"
        assert self.failedUpdateSystemTags.targetSystemName == "office-computer"
        assert self.failedUpdateSystemTags.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemTags.targetSystemComponentCount == 4
        assert self.failedUpdateSystemTags.targetId == 42
        assert self.failedUpdateSystemTags.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemTags.targetClassName == "TestTarget"
        assert self.failedUpdateSystemTags.targetClassId == 10
        assert self.failedUpdateSystemTags.targetClassCode == 256
        assert self.failedUpdateSystemTags.eventType == "failedUpdateSystemTags"
        assert self.failedUpdateSystemTags.event == "failed update system tags"
        assert self.failedUpdateSystemTags.classType == "FailedUpdateSystemTags"
        assert self.failedUpdateSystemTags.className == "FailedUpdateSystemTags"
        assert self.failedUpdateSystemTags.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemTags = FailedUpdateSystemTags()
        assert defaultFailedUpdateSystemTags.id == 0
        assert defaultFailedUpdateSystemTags.readOnly == True
        assert defaultFailedUpdateSystemTags.targetTag == ""
        assert defaultFailedUpdateSystemTags.tagAction == "update"
        assert defaultFailedUpdateSystemTags.targetSystemName == ""
        assert defaultFailedUpdateSystemTags.targetSystemMachine == ""
        assert defaultFailedUpdateSystemTags.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemTags.targetId == 0
        assert defaultFailedUpdateSystemTags.targetClassUuid == ""
        assert defaultFailedUpdateSystemTags.targetClassName == ""
        assert defaultFailedUpdateSystemTags.targetClassId == 0
        assert defaultFailedUpdateSystemTags.targetClassCode == 0
        assert defaultFailedUpdateSystemTags.eventType == "systemTagsError"
        assert defaultFailedUpdateSystemTags.event == "failed update system tags"
        assert defaultFailedUpdateSystemTags.eventCode == 500
        assert defaultFailedUpdateSystemTags.eventLevel == 2
        assert defaultFailedUpdateSystemTags.classType == "FailedUpdateSystemTags"
        assert defaultFailedUpdateSystemTags.className == "FailedUpdateSystemTags"
        assert defaultFailedUpdateSystemTags.isConform == True

        with self.assertRaises(FailedUpdateSystemTags):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(SystemTagsError):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(ClassTagsError):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemTags
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemTags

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
                FailedUpdateSystemTags(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemTags.to_dict()
        createdFailedUpdateSystemTags = FailedUpdateSystemTags.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemTags, FailedUpdateSystemTags)
        assert createdFailedUpdateSystemTags == self.failedUpdateSystemTags
        assert createdFailedUpdateSystemTags.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTags.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemTags = FailedUpdateSystemTags.__init_from_json__(self.failedUpdateSystemTags.to_json())
        assert isinstance(createdFailedUpdateSystemTags, FailedUpdateSystemTags)
        assert createdFailedUpdateSystemTags == self.failedUpdateSystemTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTags.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemTags = FailedUpdateSystemTags.__init_from_bytes__(self.failedUpdateSystemTags.to_bytes())
        assert isinstance(createdFailedUpdateSystemTags, FailedUpdateSystemTags)
        assert createdFailedUpdateSystemTags == self.failedUpdateSystemTags

        with self.assertRaises(TypeError):
            FailedUpdateSystemTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemTags.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemTags, attributeName, newValue)
            assert getattr(self.failedUpdateSystemTags, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemTags, attributeName, badValue)
            assert getattr(self.failedUpdateSystemTags, attributeName) == newValue

            self.failedUpdateSystemTags.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemTags, attributeName, newValue)
            self.failedUpdateSystemTags.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemTags.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemTags, attributeName)
            setattr(self.failedUpdateSystemTags, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemTags, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemTags.check_attributes_conformity() == False
            assert self.failedUpdateSystemTags.isConform == False
            assert str(self.failedUpdateSystemTags) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemTags, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemTags, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemTags.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemTags.targetId == 55
        assert self.failedUpdateSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTags.targetClassName == source.className
        assert self.failedUpdateSystemTags.targetClassId == 12
        assert self.failedUpdateSystemTags.targetClassCode == 0x120
        assert self.failedUpdateSystemTags.targetSystemName == source.systemName
        assert self.failedUpdateSystemTags.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTags.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemTags.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemTags.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemTags.set_target_from_instance(source) == False

        self.failedUpdateSystemTags.lock()
        assert self.failedUpdateSystemTags.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemTags.set_target_from_system(source) == True
        assert self.failedUpdateSystemTags.targetId == 55
        assert self.failedUpdateSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemTags.targetClassName == source.className
        assert self.failedUpdateSystemTags.targetClassId == 12
        assert self.failedUpdateSystemTags.targetClassCode == 0x120
        assert self.failedUpdateSystemTags.targetSystemName == source.systemName
        assert self.failedUpdateSystemTags.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemTags.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemTags.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemTags.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemTags.set_target_from_system(source) == False

        self.failedUpdateSystemTags.lock()
        assert self.failedUpdateSystemTags.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemTags.update({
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
        assert self.failedUpdateSystemTags.targetTag == "home"
        assert self.failedUpdateSystemTags.tagAction == "removed"
        assert self.failedUpdateSystemTags.targetSystemName == "new-computer"
        assert self.failedUpdateSystemTags.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemTags.targetSystemComponentCount == 5
        assert self.failedUpdateSystemTags.targetId == 43
        assert self.failedUpdateSystemTags.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemTags.targetClassName == "NewTarget"
        assert self.failedUpdateSystemTags.targetClassId == 11
        assert self.failedUpdateSystemTags.targetClassCode == 257
        assert self.failedUpdateSystemTags.description == "updated"

        assert self.failedUpdateSystemTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemTags.update("not_a_dict") == False
        assert self.failedUpdateSystemTags.update({"readOnly": True}) == True
        assert self.failedUpdateSystemTags.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemTags.to_dict()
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
        assert data["checksum"] == self.failedUpdateSystemTags.checksum
        assert "checksum" not in self.failedUpdateSystemTags.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemTags(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemTags.to_dict()) == True
        assert target == self.failedUpdateSystemTags

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemTags.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemTags.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemTags)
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
        assert self.failedUpdateSystemTags.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemTags.uuid == "restored-uuid"
        assert self.failedUpdateSystemTags.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemTags.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemTags.checksum
        assert self.failedUpdateSystemTags.restore_identity({}) == False
        assert self.failedUpdateSystemTags.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemTags.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemTags.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemTags.clone()
            assert clone.uuid != self.failedUpdateSystemTags.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemTags.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemTags = self.build_failedUpdateSystemTags(readOnly=True)
        assert lockedFailedUpdateSystemTags.unlock() == True
        assert lockedFailedUpdateSystemTags.instanceVersion == 2
        assert lockedFailedUpdateSystemTags.unlock() == False
        assert lockedFailedUpdateSystemTags.instanceVersion == 2
