"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedUpdateEventTags import *

class Test_failedUpdateEventTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateEventTags

            attribute:
                failedUpdateEventTags: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedUpdateEventTags = FailedUpdateEventTags(
            id=1,
            tagAction="update",
            targetTag="critical",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetEvent",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="eventTagsError",
            event="failed update event tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateEventTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateEventTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateEventTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateEventTags, FailedUpdateEventTags)
        assert isinstance(self.failedUpdateEventTags, EventTagsError)
        assert isinstance(self.failedUpdateEventTags, ClassTagsError)
        assert isinstance(self.failedUpdateEventTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateEventTags, ClassError)
        assert isinstance(self.failedUpdateEventTags, EventError)
        assert isinstance(self.failedUpdateEventTags, EventEvent)
        assert isinstance(self.failedUpdateEventTags, ClassEvent)
        assert isinstance(self.failedUpdateEventTags, Error)
        assert isinstance(self.failedUpdateEventTags, Event)
        assert isinstance(self.failedUpdateEventTags, MainClass)
        assert isinstance(self.failedUpdateEventTags, Exception)

        assert self.failedUpdateEventTags.id == 1
        assert self.failedUpdateEventTags.tagAction == "update"
        assert self.failedUpdateEventTags.targetTag == "critical"
        assert self.failedUpdateEventTags.targetId == 42
        assert self.failedUpdateEventTags.eventType == "eventTagsError"
        assert self.failedUpdateEventTags.event == "failed update event tags"
        assert self.failedUpdateEventTags.eventCode == 500
        assert self.failedUpdateEventTags.classType == "FailedUpdateEventTags"
        assert self.failedUpdateEventTags.className == "FailedUpdateEventTags"
        assert self.failedUpdateEventTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateEventTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventTagsError"
        assert defaultErr.event == "failed update event tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateEventTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateEventTags):
            raise defaultErr
        with self.assertRaises(EventTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateEventTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateEventTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateEventTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateEventTags.to_dict()
        createdError = FailedUpdateEventTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateEventTags)
        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateEventTags.to_json()
        createdError = FailedUpdateEventTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateEventTags)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateEventTags.to_bytes()
        createdError = FailedUpdateEventTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateEventTags)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


    """target event tests"""
    def test_set_target_from_event(self):
        sourceEvent = Event(
            id=55,
            className="CustomEvent",
            classId=12,
            classCode=0x120,
            eventId=77,
            eventType="customEvent",
            event="custom triggered",
            eventCode=202
        )

        for setTarget in (self.failedUpdateEventTags.set_target_from_event, self.failedUpdateEventTags.set_target_from_instance):
            self.failedUpdateEventTags.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedUpdateEventTags.targetId == 55
            assert self.failedUpdateEventTags.targetClassUuid == sourceEvent.uuid
            assert self.failedUpdateEventTags.targetClassName == "CustomEvent"
            assert self.failedUpdateEventTags.targetClassId == 12
            assert self.failedUpdateEventTags.targetClassCode == 0x120
            assert self.failedUpdateEventTags.targetEventId == 77
            assert self.failedUpdateEventTags.targetEventType == "customEvent"
            assert self.failedUpdateEventTags.targetEventName == "custom triggered"
            assert self.failedUpdateEventTags.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedUpdateEventTags.targetId == 55
            assert self.failedUpdateEventTags.targetEventId == 77

        self.failedUpdateEventTags.lock()
        assert self.failedUpdateEventTags.set_target_from_event(sourceEvent) == False
        assert self.failedUpdateEventTags.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedUpdateEventTags.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedUpdateEventTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedUpdateEventTags.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateEventTags.targetEventId == 88
        assert self.failedUpdateEventTags.targetEventType == "updatedEvent"
        assert self.failedUpdateEventTags.targetEventName == "updated name"
        assert self.failedUpdateEventTags.targetEventCode == 204
        assert self.failedUpdateEventTags.targetId == 43
        assert self.failedUpdateEventTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateEventTags(
            targetTag="_identity",
            tagAction="update_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventTagsError_identity",
            event="failed update event tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateEventTags_identity",
            description="instance of failed update event tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateEventTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update event tags error_identity",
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
                FailedUpdateEventTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateEventTags.__init_from_json__(instance.to_json()),
                FailedUpdateEventTags.__init_from_bytes__(instance.to_bytes())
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
