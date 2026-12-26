"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsUpdated import *

class Test_eventTagsUpdated_u(unittest.TestCase):
    """
        testing class of the EventTagsUpdated

            attribute:
                eventTagsUpdated: class to test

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
        self.eventTagsUpdated = EventTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="eventTagsEvent",
            event="event tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTagsUpdated, EventTagsUpdated)
        assert isinstance(self.eventTagsUpdated, EventTagsEvent)
        assert isinstance(self.eventTagsUpdated, ClassTagsEvent)
        assert isinstance(self.eventTagsUpdated, EventEvent)
        assert isinstance(self.eventTagsUpdated, ClassEvent)
        assert isinstance(self.eventTagsUpdated, Event)
        assert isinstance(self.eventTagsUpdated, MainClass)
        assert isinstance(self.eventTagsUpdated, Exception)

        assert self.eventTagsUpdated.id == 1
        assert self.eventTagsUpdated.tagAction == "updated"
        assert self.eventTagsUpdated.targetTag == "production"
        assert self.eventTagsUpdated.targetEventId == 100
        assert self.eventTagsUpdated.targetEventType == "systemEvent"
        assert self.eventTagsUpdated.targetEventName == "system boot"
        assert self.eventTagsUpdated.targetEventCode == 201
        assert self.eventTagsUpdated.targetId == 42
        assert self.eventTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventTagsUpdated.eventType == "eventTagsEvent"
        assert self.eventTagsUpdated.event == "event tags updated"
        assert self.eventTagsUpdated.classType == "EventTagsUpdated"
        assert self.eventTagsUpdated.className == "EventTagsUpdated"
        assert self.eventTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventTagsEvent"
        assert defaultEvt.event == "event tags updated"
        assert defaultEvt.classType == "EventTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventTagsUpdated):
            raise defaultEvt
        with self.assertRaises(EventTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            EventTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            EventTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTagsUpdated.to_dict()
        createdEvent = EventTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTagsUpdated)
        assert isinstance(createdEvent, EventTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTagsUpdated.to_json()
        createdEvent = EventTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTagsUpdated)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTagsUpdated.to_bytes()
        createdEvent = EventTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTagsUpdated)
        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventTagsUpdated.set_target_from_event, self.eventTagsUpdated.set_target_from_instance):
            self.eventTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTagsUpdated.targetId == 55
            assert self.eventTagsUpdated.targetClassUuid == sourceEvent.uuid
            assert self.eventTagsUpdated.targetClassName == "CustomEvent"
            assert self.eventTagsUpdated.targetClassId == 12
            assert self.eventTagsUpdated.targetClassCode == 0x120
            assert self.eventTagsUpdated.targetEventId == 77
            assert self.eventTagsUpdated.targetEventType == "customEvent"
            assert self.eventTagsUpdated.targetEventName == "custom triggered"
            assert self.eventTagsUpdated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTagsUpdated.targetId == 55
            assert self.eventTagsUpdated.targetEventId == 77

        self.eventTagsUpdated.lock()
        assert self.eventTagsUpdated.set_target_from_event(sourceEvent) == False
        assert self.eventTagsUpdated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTagsUpdated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTagsUpdated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTagsUpdated.targetEventId == 88
        assert self.eventTagsUpdated.targetEventType == "updatedEvent"
        assert self.eventTagsUpdated.targetEventName == "updated name"
        assert self.eventTagsUpdated.targetEventCode == 204
        assert self.eventTagsUpdated.targetId == 43
        assert self.eventTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            event="event tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTagsUpdated_identity",
            description="instance of event tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event tags updated event_identity",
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
                EventTagsUpdated.__init_from_dict__(instance.to_dict()),
                EventTagsUpdated.__init_from_json__(instance.to_json()),
                EventTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
