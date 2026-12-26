"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedAddEventTag import *

class Test_failedAddEventTag_u(unittest.TestCase):
    """
        testing class of the FailedAddEventTag

            attribute:
                failedAddEventTag: class to test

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
        self.failedAddEventTag = FailedAddEventTag(
            id=1,
            tagAction="add",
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
            event="failed add event tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddEventTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddEventTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddEventTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddEventTag, FailedAddEventTag)
        assert isinstance(self.failedAddEventTag, EventTagsError)
        assert isinstance(self.failedAddEventTag, ClassTagsError)
        assert isinstance(self.failedAddEventTag, ClassTagsEvent)
        assert isinstance(self.failedAddEventTag, ClassError)
        assert isinstance(self.failedAddEventTag, EventError)
        assert isinstance(self.failedAddEventTag, EventEvent)
        assert isinstance(self.failedAddEventTag, ClassEvent)
        assert isinstance(self.failedAddEventTag, Error)
        assert isinstance(self.failedAddEventTag, Event)
        assert isinstance(self.failedAddEventTag, MainClass)
        assert isinstance(self.failedAddEventTag, Exception)

        assert self.failedAddEventTag.id == 1
        assert self.failedAddEventTag.tagAction == "add"
        assert self.failedAddEventTag.targetTag == "critical"
        assert self.failedAddEventTag.targetId == 42
        assert self.failedAddEventTag.eventType == "eventTagsError"
        assert self.failedAddEventTag.event == "failed add event tag"
        assert self.failedAddEventTag.eventCode == 500
        assert self.failedAddEventTag.classType == "FailedAddEventTag"
        assert self.failedAddEventTag.className == "FailedAddEventTag"
        assert self.failedAddEventTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddEventTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventTagsError"
        assert defaultErr.event == "failed add event tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddEventTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddEventTag):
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
            FailedAddEventTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddEventTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddEventTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddEventTag.to_dict()
        createdError = FailedAddEventTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddEventTag)
        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddEventTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddEventTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddEventTag.to_json()
        createdError = FailedAddEventTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddEventTag)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddEventTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddEventTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddEventTag.to_bytes()
        createdError = FailedAddEventTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddEventTag)
        assert isinstance(createdError, EventTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddEventTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddEventTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddEventTag.set_target_from_event, self.failedAddEventTag.set_target_from_instance):
            self.failedAddEventTag.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedAddEventTag.targetId == 55
            assert self.failedAddEventTag.targetClassUuid == sourceEvent.uuid
            assert self.failedAddEventTag.targetClassName == "CustomEvent"
            assert self.failedAddEventTag.targetClassId == 12
            assert self.failedAddEventTag.targetClassCode == 0x120
            assert self.failedAddEventTag.targetEventId == 77
            assert self.failedAddEventTag.targetEventType == "customEvent"
            assert self.failedAddEventTag.targetEventName == "custom triggered"
            assert self.failedAddEventTag.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedAddEventTag.targetId == 55
            assert self.failedAddEventTag.targetEventId == 77

        self.failedAddEventTag.lock()
        assert self.failedAddEventTag.set_target_from_event(sourceEvent) == False
        assert self.failedAddEventTag.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedAddEventTag.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedAddEventTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedAddEventTag.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedAddEventTag.targetEventId == 88
        assert self.failedAddEventTag.targetEventType == "updatedEvent"
        assert self.failedAddEventTag.targetEventName == "updated name"
        assert self.failedAddEventTag.targetEventCode == 204
        assert self.failedAddEventTag.targetId == 43
        assert self.failedAddEventTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddEventTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            event="failed add event tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddEventTag_identity",
            description="instance of failed add event tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddEventTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add event tag error_identity",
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
                FailedAddEventTag.__init_from_dict__(instance.to_dict()),
                FailedAddEventTag.__init_from_json__(instance.to_json()),
                FailedAddEventTag.__init_from_bytes__(instance.to_bytes())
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
