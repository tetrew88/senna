"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import *

class Test_eventDispatched_u(unittest.TestCase):
    """
        testing class of the EventDispatched

            attribute:
                eventDispatched: class to test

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
        self.eventDispatched = EventDispatched(
            id=1,
            busName="core_bus",
            handlerName="",
            routingAction="dispatch",
            routingReason="published_by_sensor",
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
            eventType="eventRoutingEvent",
            event="event dispatched",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventDispatched",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventDispatched",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventDispatchedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventDispatched, EventDispatched)
        assert isinstance(self.eventDispatched, EventRoutingEvent)
        assert isinstance(self.eventDispatched, EventEvent)
        assert isinstance(self.eventDispatched, ClassEvent)
        assert isinstance(self.eventDispatched, Event)
        assert isinstance(self.eventDispatched, MainClass)
        assert isinstance(self.eventDispatched, Exception)

        assert self.eventDispatched.id == 1
        assert self.eventDispatched.busName == "core_bus"
        assert self.eventDispatched.handlerName == ""
        assert self.eventDispatched.routingAction == "dispatch"
        assert self.eventDispatched.routingReason == "published_by_sensor"
        assert self.eventDispatched.targetEventId == 100
        assert self.eventDispatched.targetEventType == "systemEvent"
        assert self.eventDispatched.targetEventName == "system boot"
        assert self.eventDispatched.targetEventCode == 201
        assert self.eventDispatched.targetId == 42
        assert self.eventDispatched.targetClassUuid == "test-target-uuid-1234"
        assert self.eventDispatched.eventType == "eventRoutingEvent"
        assert self.eventDispatched.event == "event dispatched"
        assert self.eventDispatched.classType == "EventDispatched"
        assert self.eventDispatched.className == "EventDispatched"
        assert self.eventDispatched.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventDispatched(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.busName == ""
        assert defaultEvt.handlerName == ""
        assert defaultEvt.routingAction == "dispatch"
        assert defaultEvt.routingReason == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventRoutingEvent"
        assert defaultEvt.event == "event dispatched"
        assert defaultEvt.classType == "EventDispatched"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventDispatched):
            raise defaultEvt
        with self.assertRaises(EventRoutingEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventDispatched(busName=123)
        with self.assertRaises(TypeError):
            EventDispatched(handlerName=123)
        with self.assertRaises(TypeError):
            EventDispatched(routingAction=123)
        with self.assertRaises(TypeError):
            EventDispatched(routingReason=123)
        with self.assertRaises(TypeError):
            EventDispatched(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventDispatched.to_dict()
        createdEvent = EventDispatched.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventDispatched)
        assert isinstance(createdEvent, EventRoutingEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.busName == "core_bus"
        assert createdEvent.handlerName == ""
        assert createdEvent.routingAction == "dispatch"
        assert createdEvent.routingReason == "published_by_sensor"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDispatched.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventDispatched.__init_from_dict__({"busName": "core_bus"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventDispatched.to_json()
        createdEvent = EventDispatched.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventDispatched)
        assert isinstance(createdEvent, EventRoutingEvent)
        assert createdEvent.busName == "core_bus"
        assert createdEvent.handlerName == ""
        assert createdEvent.routingAction == "dispatch"
        assert createdEvent.routingReason == "published_by_sensor"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDispatched.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventDispatched.__init_from_json__(json.dumps({"busName": "core_bus"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventDispatched.to_bytes()
        createdEvent = EventDispatched.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventDispatched)
        assert isinstance(createdEvent, EventRoutingEvent)
        assert createdEvent.busName == "core_bus"
        assert createdEvent.handlerName == ""
        assert createdEvent.routingAction == "dispatch"
        assert createdEvent.routingReason == "published_by_sensor"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDispatched.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventDispatched.__init_from_bytes__(json.dumps({"busName": "core_bus"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventDispatched.set_target_from_event, self.eventDispatched.set_target_from_instance):
            self.eventDispatched.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventDispatched.targetId == 55
            assert self.eventDispatched.targetClassUuid == sourceEvent.uuid
            assert self.eventDispatched.targetClassName == "CustomEvent"
            assert self.eventDispatched.targetClassId == 12
            assert self.eventDispatched.targetClassCode == 0x120
            assert self.eventDispatched.targetEventId == 77
            assert self.eventDispatched.targetEventType == "customEvent"
            assert self.eventDispatched.targetEventName == "custom triggered"
            assert self.eventDispatched.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventDispatched.targetId == 55
            assert self.eventDispatched.targetEventId == 77

        self.eventDispatched.lock()
        assert self.eventDispatched.set_target_from_event(sourceEvent) == False
        assert self.eventDispatched.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventDispatched.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventDispatched(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventDispatched.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventDispatched.targetEventId == 88
        assert self.eventDispatched.targetEventType == "updatedEvent"
        assert self.eventDispatched.targetEventName == "updated name"
        assert self.eventDispatched.targetEventCode == 204
        assert self.eventDispatched.targetId == 43
        assert self.eventDispatched.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDispatched(
            busName="_identity",
            handlerName="_identity",
            routingAction="dispatch_identity",
            routingReason="_identity",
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
            eventType="eventRoutingEvent_identity",
            event="event dispatched_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDispatched_identity",
            description="instance of event dispatched event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDispatched_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event dispatched event_identity",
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
                EventDispatched.__init_from_dict__(instance.to_dict()),
                EventDispatched.__init_from_json__(instance.to_json()),
                EventDispatched.__init_from_bytes__(instance.to_bytes())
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
