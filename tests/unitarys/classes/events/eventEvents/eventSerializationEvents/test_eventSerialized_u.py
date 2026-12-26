"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerialized import *

class Test_eventSerialized_u(unittest.TestCase):
    """
        testing class of the EventSerialized

            attribute:
                eventSerialized: class to test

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
        self.eventSerialized = EventSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="eventSerialized",
            event="event serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventSerialized, EventSerialized)
        assert isinstance(self.eventSerialized, EventSerializationEvent)
        assert isinstance(self.eventSerialized, ClassSerializationEvent)
        assert isinstance(self.eventSerialized, EventEvent)
        assert isinstance(self.eventSerialized, ClassEvent)
        assert isinstance(self.eventSerialized, Event)
        assert isinstance(self.eventSerialized, MainClass)
        assert isinstance(self.eventSerialized, Exception)

        assert self.eventSerialized.id == 1
        assert self.eventSerialized.serializationFormat == "json"
        assert self.eventSerialized.targetEventId == 100
        assert self.eventSerialized.targetEventType == "systemEvent"
        assert self.eventSerialized.targetEventName == "system boot"
        assert self.eventSerialized.targetEventCode == 201
        assert self.eventSerialized.targetId == 42
        assert self.eventSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.eventSerialized.targetClassName == "TestTargetEvent"
        assert self.eventSerialized.targetClassId == 10
        assert self.eventSerialized.targetClassCode == 0x100
        assert self.eventSerialized.eventType == "eventSerialized"
        assert self.eventSerialized.event == "event serialized"
        assert self.eventSerialized.classType == "EventSerialized"
        assert self.eventSerialized.className == "EventSerialized"
        assert self.eventSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventSerialized = EventSerialized(readOnly=False)
        assert defaultEventSerialized.id == 0
        assert defaultEventSerialized.serializationFormat == "json"
        assert defaultEventSerialized.targetId == 0
        assert defaultEventSerialized.targetClassUuid == ""
        assert defaultEventSerialized.eventType == "eventSerializationEvent"
        assert defaultEventSerialized.event == "event serialized"
        assert defaultEventSerialized.classType == "EventSerialized"
        assert defaultEventSerialized.className == "EventSerialized"
        assert defaultEventSerialized.isConform == True

        with self.assertRaises(EventSerialized):
            raise defaultEventSerialized
        with self.assertRaises(EventSerializationEvent):
            raise defaultEventSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEventSerialized
        with self.assertRaises(EventEvent):
            raise defaultEventSerialized
        with self.assertRaises(ClassEvent):
            raise defaultEventSerialized
        with self.assertRaises(Event):
            raise defaultEventSerialized

        with self.assertRaises(TypeError):
            EventSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            EventSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventSerialized.to_dict()
        createdEvent = EventSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventSerialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventSerialized.to_json()
        createdEvent = EventSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventSerialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.id == self.eventSerialized.id
        assert createdEvent.serializationFormat == self.eventSerialized.serializationFormat
        assert createdEvent.targetId == self.eventSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventSerialized.to_bytes()
        createdEvent = EventSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventSerialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.id == self.eventSerialized.id
        assert createdEvent.serializationFormat == self.eventSerialized.serializationFormat
        assert createdEvent.targetId == self.eventSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventSerialized.set_target_from_event, self.eventSerialized.set_target_from_instance):
            self.eventSerialized.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventSerialized.targetId == 55
            assert self.eventSerialized.targetClassUuid == sourceEvent.uuid
            assert self.eventSerialized.targetClassName == "CustomEvent"
            assert self.eventSerialized.targetClassId == 12
            assert self.eventSerialized.targetClassCode == 0x120
            assert self.eventSerialized.targetEventId == 77
            assert self.eventSerialized.targetEventType == "customEvent"
            assert self.eventSerialized.targetEventName == "custom triggered"
            assert self.eventSerialized.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventSerialized.targetId == 55
            assert self.eventSerialized.targetEventId == 77

        self.eventSerialized.lock()
        assert self.eventSerialized.set_target_from_event(sourceEvent) == False
        assert self.eventSerialized.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventSerialized.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventSerialized.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventSerialized.targetEventId == 88
        assert self.eventSerialized.targetEventType == "updatedEvent"
        assert self.eventSerialized.targetEventName == "updated name"
        assert self.eventSerialized.targetEventCode == 204
        assert self.eventSerialized.targetId == 43
        assert self.eventSerialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventSerialized(
            serializationFormat="json_identity",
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
            eventType="eventSerializationEvent_identity",
            event="event serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventSerialized_identity",
            description="instance of event serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event serialized event_identity",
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
                EventSerialized.__init_from_dict__(instance.to_dict()),
                EventSerialized.__init_from_json__(instance.to_json()),
                EventSerialized.__init_from_bytes__(instance.to_bytes())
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
