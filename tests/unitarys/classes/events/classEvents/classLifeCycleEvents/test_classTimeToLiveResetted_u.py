"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *

class Test_classTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the ClassTimeToLiveResetted

            attribute:
                classTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTimeToLiveResetted = ClassTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTimeToLiveResetted, ClassTimeToLiveResetted)
        assert isinstance(self.classTimeToLiveResetted, ClassTimeToLiveUpdated)
        assert isinstance(self.classTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.classTimeToLiveResetted, ClassEvent)
        assert isinstance(self.classTimeToLiveResetted, Event)
        assert isinstance(self.classTimeToLiveResetted, MainClass)
        assert isinstance(self.classTimeToLiveResetted, Exception)

        assert self.classTimeToLiveResetted.id == 1
        assert self.classTimeToLiveResetted.oldTimeToLive == 120
        assert self.classTimeToLiveResetted.newTimeToLive == 120
        assert self.classTimeToLiveResetted.targetId == 42
        assert self.classTimeToLiveResetted.eventType == "classLifeCycleEvent"
        assert self.classTimeToLiveResetted.event == "class time to live resetted"
        assert self.classTimeToLiveResetted.classType == "ClassTimeToLiveResetted"
        assert self.classTimeToLiveResetted.className == "ClassTimeToLiveResetted"
        assert self.classTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classLifeCycleEvent"
        assert defaultEvt.event == "class time to live resetted"
        assert defaultEvt.classType == "ClassTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(ClassTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTimeToLiveResetted.to_dict()
        createdEvent = ClassTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTimeToLiveResetted.to_json()
        createdEvent = ClassTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTimeToLiveResetted.to_bytes()
        createdEvent = ClassTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = MainClass(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.classTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.classTimeToLiveResetted.targetId == 77
        assert self.classTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.classTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.classTimeToLiveResetted.oldTimeToLive == 3600
        assert self.classTimeToLiveResetted.newTimeToLive == 3600

        assert self.classTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.classTimeToLiveResetted._readOnly = True
        assert self.classTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.classTimeToLiveResetted._readOnly = False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTimeToLiveResetted_identity",
            description="instance of class time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class time to live resetted event_identity",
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
                ClassTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                ClassTimeToLiveResetted.__init_from_json__(instance.to_json()),
                ClassTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
