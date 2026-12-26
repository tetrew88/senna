"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventUpdated import *

class Test_eventUpdated_u(unittest.TestCase):
    """
        testing class of the EventUpdated

            attribute:
                eventUpdated: class to test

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
        self.eventUpdated = EventUpdated(
            id=1,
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
            eventType="eventLifeCycleEvent",
            event="event updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventUpdated, EventUpdated)
        assert isinstance(self.eventUpdated, EventLifeCycleEvent)
        assert isinstance(self.eventUpdated, ClassLifeCycleEvent)
        assert isinstance(self.eventUpdated, EventEvent)
        assert isinstance(self.eventUpdated, ClassEvent)
        assert isinstance(self.eventUpdated, Event)
        assert isinstance(self.eventUpdated, MainClass)
        assert isinstance(self.eventUpdated, Exception)

        assert self.eventUpdated.id == 1
        assert self.eventUpdated.targetEventId == 100
        assert self.eventUpdated.targetEventType == "systemEvent"
        assert self.eventUpdated.targetEventName == "system boot"
        assert self.eventUpdated.targetEventCode == 201
        assert self.eventUpdated.targetId == 42
        assert self.eventUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventUpdated.targetClassName == "TestTargetEvent"
        assert self.eventUpdated.targetClassId == 10
        assert self.eventUpdated.targetClassCode == 0x100
        assert self.eventUpdated.eventType == "eventLifeCycleEvent"
        assert self.eventUpdated.event == "event updated"
        assert self.eventUpdated.classType == "EventUpdated"
        assert self.eventUpdated.className == "EventUpdated"
        assert self.eventUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventUpdated = EventUpdated(readOnly=False)
        assert defaultEventUpdated.id == 0
        assert defaultEventUpdated.targetId == 0
        assert defaultEventUpdated.targetClassUuid == ""
        assert defaultEventUpdated.eventType == "eventLifeCycleEvent"
        assert defaultEventUpdated.event == "event updated"
        assert defaultEventUpdated.classType == "EventUpdated"
        assert defaultEventUpdated.className == "EventUpdated"
        assert defaultEventUpdated.isConform == True

        with self.assertRaises(EventUpdated):
            raise defaultEventUpdated
        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEventUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEventUpdated
        with self.assertRaises(EventEvent):
            raise defaultEventUpdated
        with self.assertRaises(ClassEvent):
            raise defaultEventUpdated
        with self.assertRaises(Event):
            raise defaultEventUpdated

        with self.assertRaises(TypeError):
            EventUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            EventUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventUpdated.to_dict()
        createdEvent = EventUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventUpdated)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventUpdated.to_json()
        createdEvent = EventUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventUpdated)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventUpdated.id
        assert createdEvent.targetId == self.eventUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventUpdated.to_bytes()
        createdEvent = EventUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventUpdated)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventUpdated.id
        assert createdEvent.targetId == self.eventUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventUpdated.set_target_from_event, self.eventUpdated.set_target_from_instance):
            self.eventUpdated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventUpdated.targetId == 55
            assert self.eventUpdated.targetClassUuid == sourceEvent.uuid
            assert self.eventUpdated.targetClassName == "CustomEvent"
            assert self.eventUpdated.targetClassId == 12
            assert self.eventUpdated.targetClassCode == 0x120
            assert self.eventUpdated.targetEventId == 77
            assert self.eventUpdated.targetEventType == "customEvent"
            assert self.eventUpdated.targetEventName == "custom triggered"
            assert self.eventUpdated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventUpdated.targetId == 55
            assert self.eventUpdated.targetEventId == 77

        self.eventUpdated.lock()
        assert self.eventUpdated.set_target_from_event(sourceEvent) == False
        assert self.eventUpdated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventUpdated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventUpdated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventUpdated.targetEventId == 88
        assert self.eventUpdated.targetEventType == "updatedEvent"
        assert self.eventUpdated.targetEventName == "updated name"
        assert self.eventUpdated.targetEventCode == 204
        assert self.eventUpdated.targetId == 43
        assert self.eventUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUpdated(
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
            eventType="eventLifeCycleEvent_identity",
            event="event updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventUpdated_identity",
            description="instance of event updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event updated event_identity",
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
                EventUpdated.__init_from_dict__(instance.to_dict()),
                EventUpdated.__init_from_json__(instance.to_json()),
                EventUpdated.__init_from_bytes__(instance.to_bytes())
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
