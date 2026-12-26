"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagRemoved import *

class Test_eventTagRemoved_u(unittest.TestCase):
    """
        testing class of the EventTagRemoved

            attribute:
                eventTagRemoved: class to test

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
        self.eventTagRemoved = EventTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="eventTagRemoved",
            event="event tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTagRemoved, EventTagRemoved)
        assert isinstance(self.eventTagRemoved, EventTagsEvent)
        assert isinstance(self.eventTagRemoved, ClassTagsEvent)
        assert isinstance(self.eventTagRemoved, EventEvent)
        assert isinstance(self.eventTagRemoved, ClassEvent)
        assert isinstance(self.eventTagRemoved, Event)
        assert isinstance(self.eventTagRemoved, MainClass)
        assert isinstance(self.eventTagRemoved, Exception)

        assert self.eventTagRemoved.id == 1
        assert self.eventTagRemoved.targetTag == "deprecated_tag"
        assert self.eventTagRemoved.tagAction == "removed"
        assert self.eventTagRemoved.targetEventId == 100
        assert self.eventTagRemoved.targetEventType == "systemEvent"
        assert self.eventTagRemoved.targetEventName == "system boot"
        assert self.eventTagRemoved.targetEventCode == 201
        assert self.eventTagRemoved.targetId == 42
        assert self.eventTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.eventTagRemoved.targetClassName == "TestTargetEvent"
        assert self.eventTagRemoved.targetClassId == 10
        assert self.eventTagRemoved.targetClassCode == 0x100
        assert self.eventTagRemoved.eventType == "eventTagRemoved"
        assert self.eventTagRemoved.event == "event tag removed"
        assert self.eventTagRemoved.classType == "EventTagRemoved"
        assert self.eventTagRemoved.className == "EventTagRemoved"
        assert self.eventTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventTagRemoved = EventTagRemoved(readOnly=False)
        assert defaultEventTagRemoved.id == 0
        assert defaultEventTagRemoved.targetTag == ""
        assert defaultEventTagRemoved.tagAction == "removed"
        assert defaultEventTagRemoved.targetId == 0
        assert defaultEventTagRemoved.targetClassUuid == ""
        assert defaultEventTagRemoved.eventType == "eventTagsEvent"
        assert defaultEventTagRemoved.event == "event tag removed"
        assert defaultEventTagRemoved.classType == "EventTagRemoved"
        assert defaultEventTagRemoved.className == "EventTagRemoved"
        assert defaultEventTagRemoved.isConform == True

        with self.assertRaises(EventTagRemoved):
            raise defaultEventTagRemoved

        with self.assertRaises(EventTagsEvent):
            raise defaultEventTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultEventTagRemoved
        with self.assertRaises(EventEvent):
            raise defaultEventTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultEventTagRemoved

        with self.assertRaises(Event):
            raise defaultEventTagRemoved

        with self.assertRaises(TypeError):
            EventTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            EventTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            EventTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTagRemoved.to_dict()
        createdEvent = EventTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTagRemoved)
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
        assert createdEvent.eventType == "eventTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            EventTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTagRemoved.to_json()
        createdEvent = EventTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTagRemoved)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagRemoved.id
        assert createdEvent.targetTag == self.eventTagRemoved.targetTag
        assert createdEvent.tagAction == self.eventTagRemoved.tagAction
        assert createdEvent.targetId == self.eventTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            EventTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTagRemoved.to_bytes()
        createdEvent = EventTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTagRemoved)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagRemoved.id
        assert createdEvent.targetTag == self.eventTagRemoved.targetTag
        assert createdEvent.tagAction == self.eventTagRemoved.tagAction
        assert createdEvent.targetId == self.eventTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            EventTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventTagRemoved.set_target_from_event, self.eventTagRemoved.set_target_from_instance):
            self.eventTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTagRemoved.targetId == 55
            assert self.eventTagRemoved.targetClassUuid == sourceEvent.uuid
            assert self.eventTagRemoved.targetClassName == "CustomEvent"
            assert self.eventTagRemoved.targetClassId == 12
            assert self.eventTagRemoved.targetClassCode == 0x120
            assert self.eventTagRemoved.targetEventId == 77
            assert self.eventTagRemoved.targetEventType == "customEvent"
            assert self.eventTagRemoved.targetEventName == "custom triggered"
            assert self.eventTagRemoved.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTagRemoved.targetId == 55
            assert self.eventTagRemoved.targetEventId == 77

        self.eventTagRemoved.lock()
        assert self.eventTagRemoved.set_target_from_event(sourceEvent) == False
        assert self.eventTagRemoved.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTagRemoved.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTagRemoved.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTagRemoved.targetEventId == 88
        assert self.eventTagRemoved.targetEventType == "updatedEvent"
        assert self.eventTagRemoved.targetEventName == "updated name"
        assert self.eventTagRemoved.targetEventCode == 204
        assert self.eventTagRemoved.targetId == 43
        assert self.eventTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            event="event tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTagRemoved_identity",
            description="instance of event tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event tag removed event_identity",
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
                EventTagRemoved.__init_from_dict__(instance.to_dict()),
                EventTagRemoved.__init_from_json__(instance.to_json()),
                EventTagRemoved.__init_from_bytes__(instance.to_bytes())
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
