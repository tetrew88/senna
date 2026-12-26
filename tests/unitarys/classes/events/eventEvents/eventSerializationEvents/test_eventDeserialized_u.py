"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventDeserialized import *

class Test_eventDeserialized_u(unittest.TestCase):
    """
        testing class of the EventDeserialized

            attribute:
                eventDeserialized: class to test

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
        self.eventDeserialized = EventDeserialized(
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
            eventType="eventDeserialized",
            event="event deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventDeserialized, EventDeserialized)
        assert isinstance(self.eventDeserialized, EventSerializationEvent)
        assert isinstance(self.eventDeserialized, ClassSerializationEvent)
        assert isinstance(self.eventDeserialized, EventEvent)
        assert isinstance(self.eventDeserialized, ClassEvent)
        assert isinstance(self.eventDeserialized, Event)
        assert isinstance(self.eventDeserialized, MainClass)
        assert isinstance(self.eventDeserialized, Exception)

        assert self.eventDeserialized.id == 1
        assert self.eventDeserialized.serializationFormat == "json"
        assert self.eventDeserialized.targetEventId == 100
        assert self.eventDeserialized.targetEventType == "systemEvent"
        assert self.eventDeserialized.targetEventName == "system boot"
        assert self.eventDeserialized.targetEventCode == 201
        assert self.eventDeserialized.targetId == 42
        assert self.eventDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.eventDeserialized.targetClassName == "TestTargetEvent"
        assert self.eventDeserialized.targetClassId == 10
        assert self.eventDeserialized.targetClassCode == 0x100
        assert self.eventDeserialized.eventType == "eventDeserialized"
        assert self.eventDeserialized.event == "event deserialized"
        assert self.eventDeserialized.classType == "EventDeserialized"
        assert self.eventDeserialized.className == "EventDeserialized"
        assert self.eventDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventDeserialized = EventDeserialized(readOnly=False)
        assert defaultEventDeserialized.id == 0
        assert defaultEventDeserialized.serializationFormat == "json"
        assert defaultEventDeserialized.targetId == 0
        assert defaultEventDeserialized.targetClassUuid == ""
        assert defaultEventDeserialized.eventType == "eventSerializationEvent"
        assert defaultEventDeserialized.event == "event deserialized"
        assert defaultEventDeserialized.classType == "EventDeserialized"
        assert defaultEventDeserialized.className == "EventDeserialized"
        assert defaultEventDeserialized.isConform == True

        with self.assertRaises(EventDeserialized):
            raise defaultEventDeserialized
        with self.assertRaises(EventSerializationEvent):
            raise defaultEventDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEventDeserialized
        with self.assertRaises(EventEvent):
            raise defaultEventDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultEventDeserialized
        with self.assertRaises(Event):
            raise defaultEventDeserialized

        with self.assertRaises(TypeError):
            EventDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            EventDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventDeserialized.to_dict()
        createdEvent = EventDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventDeserialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventDeserialized.to_json()
        createdEvent = EventDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventDeserialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.id == self.eventDeserialized.id
        assert createdEvent.serializationFormat == self.eventDeserialized.serializationFormat
        assert createdEvent.targetId == self.eventDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventDeserialized.to_bytes()
        createdEvent = EventDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventDeserialized)
        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.id == self.eventDeserialized.id
        assert createdEvent.serializationFormat == self.eventDeserialized.serializationFormat
        assert createdEvent.targetId == self.eventDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventDeserialized.set_target_from_event, self.eventDeserialized.set_target_from_instance):
            self.eventDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventDeserialized.targetId == 55
            assert self.eventDeserialized.targetClassUuid == sourceEvent.uuid
            assert self.eventDeserialized.targetClassName == "CustomEvent"
            assert self.eventDeserialized.targetClassId == 12
            assert self.eventDeserialized.targetClassCode == 0x120
            assert self.eventDeserialized.targetEventId == 77
            assert self.eventDeserialized.targetEventType == "customEvent"
            assert self.eventDeserialized.targetEventName == "custom triggered"
            assert self.eventDeserialized.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventDeserialized.targetId == 55
            assert self.eventDeserialized.targetEventId == 77

        self.eventDeserialized.lock()
        assert self.eventDeserialized.set_target_from_event(sourceEvent) == False
        assert self.eventDeserialized.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventDeserialized.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventDeserialized.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventDeserialized.targetEventId == 88
        assert self.eventDeserialized.targetEventType == "updatedEvent"
        assert self.eventDeserialized.targetEventName == "updated name"
        assert self.eventDeserialized.targetEventCode == 204
        assert self.eventDeserialized.targetId == 43
        assert self.eventDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDeserialized(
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
            event="event deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDeserialized_identity",
            description="instance of event deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event deserialized event_identity",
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
                EventDeserialized.__init_from_dict__(instance.to_dict()),
                EventDeserialized.__init_from_json__(instance.to_json()),
                EventDeserialized.__init_from_bytes__(instance.to_bytes())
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
