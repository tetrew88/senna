"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagAdded import *

class Test_eventTagAdded_u(unittest.TestCase):
    """
        testing class of the EventTagAdded

            attribute:
                eventTagAdded: class to test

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
        self.eventTagAdded = EventTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="eventTagAdded",
            event="event tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTagAdded, EventTagAdded)
        assert isinstance(self.eventTagAdded, EventTagsEvent)
        assert isinstance(self.eventTagAdded, ClassTagsEvent)
        assert isinstance(self.eventTagAdded, EventEvent)
        assert isinstance(self.eventTagAdded, ClassEvent)
        assert isinstance(self.eventTagAdded, Event)
        assert isinstance(self.eventTagAdded, MainClass)
        assert isinstance(self.eventTagAdded, Exception)

        assert self.eventTagAdded.id == 1
        assert self.eventTagAdded.targetTag == "production_ready"
        assert self.eventTagAdded.tagAction == "added"
        assert self.eventTagAdded.targetEventId == 100
        assert self.eventTagAdded.targetEventType == "systemEvent"
        assert self.eventTagAdded.targetEventName == "system boot"
        assert self.eventTagAdded.targetEventCode == 201
        assert self.eventTagAdded.targetId == 42
        assert self.eventTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.eventTagAdded.targetClassName == "TestTargetEvent"
        assert self.eventTagAdded.targetClassId == 10
        assert self.eventTagAdded.targetClassCode == 0x100
        assert self.eventTagAdded.eventType == "eventTagAdded"
        assert self.eventTagAdded.event == "event tag added"
        assert self.eventTagAdded.classType == "EventTagAdded"
        assert self.eventTagAdded.className == "EventTagAdded"
        assert self.eventTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventTagAdded = EventTagAdded(readOnly=False)
        assert defaultEventTagAdded.id == 0
        assert defaultEventTagAdded.targetTag == ""
        assert defaultEventTagAdded.tagAction == "added"
        assert defaultEventTagAdded.targetId == 0
        assert defaultEventTagAdded.targetClassUuid == ""
        assert defaultEventTagAdded.eventType == "eventTagsEvent"
        assert defaultEventTagAdded.event == "event tag added"
        assert defaultEventTagAdded.classType == "EventTagAdded"
        assert defaultEventTagAdded.className == "EventTagAdded"
        assert defaultEventTagAdded.isConform == True

        with self.assertRaises(EventTagAdded):
            raise defaultEventTagAdded

        with self.assertRaises(EventTagsEvent):
            raise defaultEventTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultEventTagAdded
        with self.assertRaises(EventEvent):
            raise defaultEventTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultEventTagAdded

        with self.assertRaises(Event):
            raise defaultEventTagAdded

        with self.assertRaises(TypeError):
            EventTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            EventTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            EventTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTagAdded.to_dict()
        createdEvent = EventTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTagAdded)
        assert isinstance(createdEvent, EventTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            EventTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTagAdded.to_json()
        createdEvent = EventTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTagAdded)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagAdded.id
        assert createdEvent.targetTag == self.eventTagAdded.targetTag
        assert createdEvent.tagAction == self.eventTagAdded.tagAction
        assert createdEvent.targetId == self.eventTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            EventTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTagAdded.to_bytes()
        createdEvent = EventTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTagAdded)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagAdded.id
        assert createdEvent.targetTag == self.eventTagAdded.targetTag
        assert createdEvent.tagAction == self.eventTagAdded.tagAction
        assert createdEvent.targetId == self.eventTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            EventTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventTagAdded.set_target_from_event, self.eventTagAdded.set_target_from_instance):
            self.eventTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTagAdded.targetId == 55
            assert self.eventTagAdded.targetClassUuid == sourceEvent.uuid
            assert self.eventTagAdded.targetClassName == "CustomEvent"
            assert self.eventTagAdded.targetClassId == 12
            assert self.eventTagAdded.targetClassCode == 0x120
            assert self.eventTagAdded.targetEventId == 77
            assert self.eventTagAdded.targetEventType == "customEvent"
            assert self.eventTagAdded.targetEventName == "custom triggered"
            assert self.eventTagAdded.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTagAdded.targetId == 55
            assert self.eventTagAdded.targetEventId == 77

        self.eventTagAdded.lock()
        assert self.eventTagAdded.set_target_from_event(sourceEvent) == False
        assert self.eventTagAdded.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTagAdded.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTagAdded.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTagAdded.targetEventId == 88
        assert self.eventTagAdded.targetEventType == "updatedEvent"
        assert self.eventTagAdded.targetEventName == "updated name"
        assert self.eventTagAdded.targetEventCode == 204
        assert self.eventTagAdded.targetId == 43
        assert self.eventTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            eventType="eventTagsEvent_identity",
            event="event tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTagAdded_identity",
            description="instance of event tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event tag added event_identity",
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
                EventTagAdded.__init_from_dict__(instance.to_dict()),
                EventTagAdded.__init_from_json__(instance.to_json()),
                EventTagAdded.__init_from_bytes__(instance.to_bytes())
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
