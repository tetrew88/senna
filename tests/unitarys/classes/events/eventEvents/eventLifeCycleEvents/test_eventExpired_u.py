"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventExpired import *

class Test_eventExpired_u(unittest.TestCase):
    """
        testing class of the EventExpired

            attribute:
                eventExpired: class to test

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
        self.eventExpired = EventExpired(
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
            eventType="eventExpired",
            event="event expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventExpired, EventExpired)
        assert isinstance(self.eventExpired, EventLifeCycleEvent)
        assert isinstance(self.eventExpired, ClassLifeCycleEvent)
        assert isinstance(self.eventExpired, EventEvent)
        assert isinstance(self.eventExpired, ClassEvent)
        assert isinstance(self.eventExpired, Event)
        assert isinstance(self.eventExpired, MainClass)
        assert isinstance(self.eventExpired, Exception)

        assert self.eventExpired.id == 1
        assert self.eventExpired.targetEventId == 100
        assert self.eventExpired.targetEventType == "systemEvent"
        assert self.eventExpired.targetEventName == "system boot"
        assert self.eventExpired.targetEventCode == 201
        assert self.eventExpired.targetId == 42
        assert self.eventExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.eventExpired.targetClassName == "TestTargetEvent"
        assert self.eventExpired.targetClassId == 10
        assert self.eventExpired.targetClassCode == 0x100
        assert self.eventExpired.eventType == "eventExpired"
        assert self.eventExpired.event == "event expired"
        assert self.eventExpired.classType == "EventExpired"
        assert self.eventExpired.className == "EventExpired"
        assert self.eventExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventExpired = EventExpired(readOnly=False)
        assert defaultEventExpired.id == 0
        assert defaultEventExpired.targetId == 0
        assert defaultEventExpired.targetClassUuid == ""
        assert defaultEventExpired.eventType == "eventLifeCycleEvent"
        assert defaultEventExpired.event == "event expired"
        assert defaultEventExpired.classType == "EventExpired"
        assert defaultEventExpired.className == "EventExpired"
        assert defaultEventExpired.isConform == True

        with self.assertRaises(EventExpired):
            raise defaultEventExpired
        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEventExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEventExpired
        with self.assertRaises(EventEvent):
            raise defaultEventExpired
        with self.assertRaises(ClassEvent):
            raise defaultEventExpired
        with self.assertRaises(Event):
            raise defaultEventExpired

        with self.assertRaises(TypeError):
            EventExpired(id="bad_int")
        with self.assertRaises(TypeError):
            EventExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventExpired.to_dict()
        createdEvent = EventExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventExpired)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventExpired.to_json()
        createdEvent = EventExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventExpired)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventExpired.id
        assert createdEvent.targetId == self.eventExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventExpired.to_bytes()
        createdEvent = EventExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventExpired)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert createdEvent.id == self.eventExpired.id
        assert createdEvent.targetId == self.eventExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventExpired.set_target_from_event, self.eventExpired.set_target_from_instance):
            self.eventExpired.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventExpired.targetId == 55
            assert self.eventExpired.targetClassUuid == sourceEvent.uuid
            assert self.eventExpired.targetClassName == "CustomEvent"
            assert self.eventExpired.targetClassId == 12
            assert self.eventExpired.targetClassCode == 0x120
            assert self.eventExpired.targetEventId == 77
            assert self.eventExpired.targetEventType == "customEvent"
            assert self.eventExpired.targetEventName == "custom triggered"
            assert self.eventExpired.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventExpired.targetId == 55
            assert self.eventExpired.targetEventId == 77

        self.eventExpired.lock()
        assert self.eventExpired.set_target_from_event(sourceEvent) == False
        assert self.eventExpired.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventExpired.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventExpired.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventExpired.targetEventId == 88
        assert self.eventExpired.targetEventType == "updatedEvent"
        assert self.eventExpired.targetEventName == "updated name"
        assert self.eventExpired.targetEventCode == 204
        assert self.eventExpired.targetId == 43
        assert self.eventExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventExpired(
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
            event="event expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventExpired_identity",
            description="instance of event expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event expired event_identity",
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
                EventExpired.__init_from_dict__(instance.to_dict()),
                EventExpired.__init_from_json__(instance.to_json()),
                EventExpired.__init_from_bytes__(instance.to_bytes())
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
