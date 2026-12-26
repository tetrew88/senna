"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventUnregistered import *

class Test_eventUnregistered_u(unittest.TestCase):
    """
        testing class of the EventUnregistered

            attribute:
                eventUnregistered: class to test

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
        self.eventUnregistered = EventUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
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
            eventType="eventStorageEvent",
            event="event unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventUnregistered, EventUnregistered)
        assert isinstance(self.eventUnregistered, EventStorageEvent)
        assert isinstance(self.eventUnregistered, ClassStorageEvent)
        assert isinstance(self.eventUnregistered, EventEvent)
        assert isinstance(self.eventUnregistered, ClassEvent)
        assert isinstance(self.eventUnregistered, Event)
        assert isinstance(self.eventUnregistered, MainClass)
        assert isinstance(self.eventUnregistered, Exception)

        assert self.eventUnregistered.id == 1
        assert self.eventUnregistered.storageName == "memory_registry"
        assert self.eventUnregistered.storageAction == "unregister"
        assert self.eventUnregistered.targetEventId == 100
        assert self.eventUnregistered.targetEventType == "systemEvent"
        assert self.eventUnregistered.targetEventName == "system boot"
        assert self.eventUnregistered.targetEventCode == 201
        assert self.eventUnregistered.targetId == 42
        assert self.eventUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.eventUnregistered.eventType == "eventStorageEvent"
        assert self.eventUnregistered.event == "event unregistered"
        assert self.eventUnregistered.classType == "EventUnregistered"
        assert self.eventUnregistered.className == "EventUnregistered"
        assert self.eventUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventStorageEvent"
        assert defaultEvt.event == "event unregistered"
        assert defaultEvt.classType == "EventUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventUnregistered):
            raise defaultEvt
        with self.assertRaises(EventStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            EventUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            EventUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventUnregistered.to_dict()
        createdEvent = EventUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventUnregistered)
        assert isinstance(createdEvent, EventStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventUnregistered.to_json()
        createdEvent = EventUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventUnregistered)
        assert isinstance(createdEvent, EventStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventUnregistered.to_bytes()
        createdEvent = EventUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventUnregistered)
        assert isinstance(createdEvent, EventStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventUnregistered.set_target_from_event, self.eventUnregistered.set_target_from_instance):
            self.eventUnregistered.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventUnregistered.targetId == 55
            assert self.eventUnregistered.targetClassUuid == sourceEvent.uuid
            assert self.eventUnregistered.targetClassName == "CustomEvent"
            assert self.eventUnregistered.targetClassId == 12
            assert self.eventUnregistered.targetClassCode == 0x120
            assert self.eventUnregistered.targetEventId == 77
            assert self.eventUnregistered.targetEventType == "customEvent"
            assert self.eventUnregistered.targetEventName == "custom triggered"
            assert self.eventUnregistered.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventUnregistered.targetId == 55
            assert self.eventUnregistered.targetEventId == 77

        self.eventUnregistered.lock()
        assert self.eventUnregistered.set_target_from_event(sourceEvent) == False
        assert self.eventUnregistered.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventUnregistered.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventUnregistered.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventUnregistered.targetEventId == 88
        assert self.eventUnregistered.targetEventType == "updatedEvent"
        assert self.eventUnregistered.targetEventName == "updated name"
        assert self.eventUnregistered.targetEventCode == 204
        assert self.eventUnregistered.targetId == 43
        assert self.eventUnregistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUnregistered(
            storageName="_identity",
            storageAction="unregister_identity",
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
            eventType="eventStorageEvent_identity",
            event="event unregistered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventUnregistered_identity",
            description="instance of event unregistered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUnregistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event unregistered event_identity",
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
                EventUnregistered.__init_from_dict__(instance.to_dict()),
                EventUnregistered.__init_from_json__(instance.to_json()),
                EventUnregistered.__init_from_bytes__(instance.to_bytes())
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
