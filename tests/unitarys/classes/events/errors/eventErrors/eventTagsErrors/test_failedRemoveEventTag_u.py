"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedRemoveEventTag import *

class Test_failedRemoveEventTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveEventTag

            attribute:
                failedRemoveEventTag: class to test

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
        self.failedRemoveEventTag = FailedRemoveEventTag(
            id=1,
            tagAction="remove",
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
            event="failed remove event tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveEventTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveEventTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRemoveEventTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRemoveEventTag, FailedRemoveEventTag)
        assert isinstance(self.failedRemoveEventTag, EventTagsError)
        assert isinstance(self.failedRemoveEventTag, ClassTagsError)
        assert isinstance(self.failedRemoveEventTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveEventTag, ClassError)
        assert isinstance(self.failedRemoveEventTag, EventError)
        assert isinstance(self.failedRemoveEventTag, EventEvent)
        assert isinstance(self.failedRemoveEventTag, ClassEvent)
        assert isinstance(self.failedRemoveEventTag, Error)
        assert isinstance(self.failedRemoveEventTag, Event)
        assert isinstance(self.failedRemoveEventTag, MainClass)
        assert isinstance(self.failedRemoveEventTag, Exception)

        assert self.failedRemoveEventTag.id == 1
        assert self.failedRemoveEventTag.tagAction == "remove"
        assert self.failedRemoveEventTag.targetTag == "critical"
        assert self.failedRemoveEventTag.targetId == 42
        assert self.failedRemoveEventTag.eventType == "eventTagsError"
        assert self.failedRemoveEventTag.event == "failed remove event tag"
        assert self.failedRemoveEventTag.eventCode == 500
        assert self.failedRemoveEventTag.classType == "FailedRemoveEventTag"
        assert self.failedRemoveEventTag.className == "FailedRemoveEventTag"
        assert self.failedRemoveEventTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveEventTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventTagsError"
        assert defaultErr.event == "failed remove event tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveEventTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveEventTag):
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
            FailedRemoveEventTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveEventTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveEventTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveEventTag.to_dict()
        createdError = FailedRemoveEventTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveEventTag)
        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveEventTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveEventTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveEventTag.to_json()
        createdError = FailedRemoveEventTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveEventTag)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveEventTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveEventTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveEventTag.to_bytes()
        createdError = FailedRemoveEventTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveEventTag)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveEventTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveEventTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRemoveEventTag.set_target_from_event, self.failedRemoveEventTag.set_target_from_instance):
            self.failedRemoveEventTag.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedRemoveEventTag.targetId == 55
            assert self.failedRemoveEventTag.targetClassUuid == sourceEvent.uuid
            assert self.failedRemoveEventTag.targetClassName == "CustomEvent"
            assert self.failedRemoveEventTag.targetClassId == 12
            assert self.failedRemoveEventTag.targetClassCode == 0x120
            assert self.failedRemoveEventTag.targetEventId == 77
            assert self.failedRemoveEventTag.targetEventType == "customEvent"
            assert self.failedRemoveEventTag.targetEventName == "custom triggered"
            assert self.failedRemoveEventTag.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedRemoveEventTag.targetId == 55
            assert self.failedRemoveEventTag.targetEventId == 77

        self.failedRemoveEventTag.lock()
        assert self.failedRemoveEventTag.set_target_from_event(sourceEvent) == False
        assert self.failedRemoveEventTag.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedRemoveEventTag.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedRemoveEventTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedRemoveEventTag.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRemoveEventTag.targetEventId == 88
        assert self.failedRemoveEventTag.targetEventType == "updatedEvent"
        assert self.failedRemoveEventTag.targetEventName == "updated name"
        assert self.failedRemoveEventTag.targetEventCode == 204
        assert self.failedRemoveEventTag.targetId == 43
        assert self.failedRemoveEventTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRemoveEventTag(
            targetTag="_identity",
            tagAction="remove_identity",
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
            event="failed remove event tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRemoveEventTag_identity",
            description="instance of failed remove event tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRemoveEventTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed remove event tag error_identity",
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
                FailedRemoveEventTag.__init_from_dict__(instance.to_dict()),
                FailedRemoveEventTag.__init_from_json__(instance.to_json()),
                FailedRemoveEventTag.__init_from_bytes__(instance.to_bytes())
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
