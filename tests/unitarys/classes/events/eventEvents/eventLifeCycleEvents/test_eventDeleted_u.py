"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventDeleted import *

class Test_eventDeleted_u(unittest.TestCase):
    """
        testing class of the EventDeleted

            attribute:
                eventDeleted: class to test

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
        self.eventDeleted = EventDeleted(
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
            event="event deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventDeleted, EventDeleted)
        assert isinstance(self.eventDeleted, EventLifeCycleEvent)
        assert isinstance(self.eventDeleted, ClassLifeCycleEvent)
        assert isinstance(self.eventDeleted, EventEvent)
        assert isinstance(self.eventDeleted, ClassEvent)
        assert isinstance(self.eventDeleted, Event)
        assert isinstance(self.eventDeleted, MainClass)
        assert isinstance(self.eventDeleted, Exception)

        assert self.eventDeleted.id == 1
        assert self.eventDeleted.targetEventId == 100
        assert self.eventDeleted.targetEventType == "systemEvent"
        assert self.eventDeleted.targetEventName == "system boot"
        assert self.eventDeleted.targetEventCode == 201
        assert self.eventDeleted.targetId == 42
        assert self.eventDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.eventDeleted.targetClassName == "TestTargetEvent"
        assert self.eventDeleted.targetClassId == 10
        assert self.eventDeleted.targetClassCode == 0x100
        assert self.eventDeleted.eventType == "eventLifeCycleEvent"
        assert self.eventDeleted.event == "event deleted"
        assert self.eventDeleted.classType == "EventDeleted"
        assert self.eventDeleted.className == "EventDeleted"
        assert self.eventDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventDeleted = EventDeleted(readOnly=False)
        assert defaultEventDeleted.id == 0
        assert defaultEventDeleted.targetId == 0
        assert defaultEventDeleted.targetClassUuid == ""
        assert defaultEventDeleted.eventType == "eventLifeCycleEvent"
        assert defaultEventDeleted.event == "event deleted"
        assert defaultEventDeleted.classType == "EventDeleted"
        assert defaultEventDeleted.className == "EventDeleted"
        assert defaultEventDeleted.isConform == True

        with self.assertRaises(EventDeleted):
            raise defaultEventDeleted
        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEventDeleted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEventDeleted
        with self.assertRaises(EventEvent):
            raise defaultEventDeleted
        with self.assertRaises(ClassEvent):
            raise defaultEventDeleted
        with self.assertRaises(Event):
            raise defaultEventDeleted

        with self.assertRaises(TypeError):
            EventDeleted(id="bad_int")
        with self.assertRaises(TypeError):
            EventDeleted(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventDeleted(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventDeleted.to_dict()
        createdEvent = EventDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventDeleted)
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
            EventDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventDeleted.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventDeleted.to_json()
        createdEvent = EventDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventDeleted)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventDeleted.id
        assert createdEvent.targetId == self.eventDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventDeleted.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventDeleted.to_bytes()
        createdEvent = EventDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventDeleted)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventDeleted.id
        assert createdEvent.targetId == self.eventDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventDeleted.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventDeleted.set_target_from_event, self.eventDeleted.set_target_from_instance):
            self.eventDeleted.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventDeleted.targetId == 55
            assert self.eventDeleted.targetClassUuid == sourceEvent.uuid
            assert self.eventDeleted.targetClassName == "CustomEvent"
            assert self.eventDeleted.targetClassId == 12
            assert self.eventDeleted.targetClassCode == 0x120
            assert self.eventDeleted.targetEventId == 77
            assert self.eventDeleted.targetEventType == "customEvent"
            assert self.eventDeleted.targetEventName == "custom triggered"
            assert self.eventDeleted.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventDeleted.targetId == 55
            assert self.eventDeleted.targetEventId == 77

        self.eventDeleted.lock()
        assert self.eventDeleted.set_target_from_event(sourceEvent) == False
        assert self.eventDeleted.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventDeleted.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventDeleted.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventDeleted.targetEventId == 88
        assert self.eventDeleted.targetEventType == "updatedEvent"
        assert self.eventDeleted.targetEventName == "updated name"
        assert self.eventDeleted.targetEventCode == 204
        assert self.eventDeleted.targetId == 43
        assert self.eventDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDeleted(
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
            event="event deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDeleted_identity",
            description="instance of event deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event deleted event_identity",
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
                EventDeleted.__init_from_dict__(instance.to_dict()),
                EventDeleted.__init_from_json__(instance.to_json()),
                EventDeleted.__init_from_bytes__(instance.to_bytes())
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
