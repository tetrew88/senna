"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *

class Test_classLocked_u(unittest.TestCase):
    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classLocked = ClassLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLocked",
            event="class locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLocked, ClassLocked)
        assert isinstance(self.classLocked, ClassStateChanged)
        assert isinstance(self.classLocked, ClassStateEvent)
        assert isinstance(self.classLocked, ClassEvent)
        assert isinstance(self.classLocked, Event)
        assert isinstance(self.classLocked, MainClass)
        assert isinstance(self.classLocked, Exception)

        assert self.classLocked.stateName == "readOnly"
        assert self.classLocked.oldState == "False"
        assert self.classLocked.newState == "True"
        assert self.classLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassLocked(readOnly=False)
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassLocked):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassLocked(stateName=123)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        created = ClassLocked.__init_from_dict__(self.classLocked.to_dict())
        assert isinstance(created, ClassLocked)
        assert created.stateName == "readOnly"
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        created = ClassLocked.__init_from_json__(self.classLocked.to_json())
        assert isinstance(created, ClassLocked)
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        created = ClassLocked.__init_from_bytes__(self.classLocked.to_bytes())
        assert isinstance(created, ClassLocked)
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_bytes__(False)


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateEvent_identity",
            event="class locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassLocked_identity",
            description="instance of class locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class locked event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                ClassLocked.__init_from_dict__(instance.to_dict()),
                ClassLocked.__init_from_json__(instance.to_json()),
                ClassLocked.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
