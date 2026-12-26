"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import *

class Test_eventHandlerFailed_u(unittest.TestCase):
    """
        testing class of the EventHandlerFailed

            attribute:
                eventHandlerFailed: class to test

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
        self.eventHandlerFailed = EventHandlerFailed(
            id=1,
            busName="core_bus",
            handlerName="alert_handler",
            routingAction="handle",
            routingReason="handler_exception",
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
            eventType="eventRoutingError",
            event="event handler failed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventHandlerFailed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventHandlerFailed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventHandlerFailedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventHandlerFailed, EventHandlerFailed)
        assert isinstance(self.eventHandlerFailed, EventRoutingError)
        assert isinstance(self.eventHandlerFailed, ClassError)
        assert isinstance(self.eventHandlerFailed, EventRoutingEvent)
        assert isinstance(self.eventHandlerFailed, EventError)
        assert isinstance(self.eventHandlerFailed, EventEvent)
        assert isinstance(self.eventHandlerFailed, ClassEvent)
        assert isinstance(self.eventHandlerFailed, Error)
        assert isinstance(self.eventHandlerFailed, Event)
        assert isinstance(self.eventHandlerFailed, MainClass)
        assert isinstance(self.eventHandlerFailed, Exception)

        assert self.eventHandlerFailed.id == 1
        assert self.eventHandlerFailed.busName == "core_bus"
        assert self.eventHandlerFailed.handlerName == "alert_handler"
        assert self.eventHandlerFailed.routingAction == "handle"
        assert self.eventHandlerFailed.routingReason == "handler_exception"
        assert self.eventHandlerFailed.targetId == 42
        assert self.eventHandlerFailed.eventType == "eventRoutingError"
        assert self.eventHandlerFailed.event == "event handler failed"
        assert self.eventHandlerFailed.eventCode == 500
        assert self.eventHandlerFailed.classType == "EventHandlerFailed"
        assert self.eventHandlerFailed.className == "EventHandlerFailed"
        assert self.eventHandlerFailed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventHandlerFailed(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.busName == ""
        assert defaultErr.handlerName == ""
        assert defaultErr.routingAction == "handle"
        assert defaultErr.routingReason == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventRoutingError"
        assert defaultErr.event == "event handler failed"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventHandlerFailed"
        assert defaultErr.isConform == True

        with self.assertRaises(EventHandlerFailed):
            raise defaultErr
        with self.assertRaises(EventRoutingError):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(EventRoutingEvent):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            EventHandlerFailed(busName=123)
        with self.assertRaises(TypeError):
            EventHandlerFailed(handlerName=123)
        with self.assertRaises(TypeError):
            EventHandlerFailed(routingAction=123)
        with self.assertRaises(TypeError):
            EventHandlerFailed(routingReason=123)
        with self.assertRaises(TypeError):
            EventHandlerFailed(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventHandlerFailed.to_dict()
        createdError = EventHandlerFailed.__init_from_dict__(validDict)

        assert isinstance(createdError, EventHandlerFailed)
        assert isinstance(createdError, EventRoutingError)
        assert isinstance(createdError, EventRoutingEvent)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.busName == "core_bus"
        assert createdError.handlerName == "alert_handler"
        assert createdError.routingAction == "handle"
        assert createdError.routingReason == "handler_exception"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventHandlerFailed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventHandlerFailed.__init_from_dict__({"busName": "core_bus"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventHandlerFailed.to_json()
        createdError = EventHandlerFailed.__init_from_json__(validJson)

        assert isinstance(createdError, EventHandlerFailed)
        assert isinstance(createdError, EventRoutingError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventHandlerFailed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventHandlerFailed.__init_from_json__(json.dumps({"busName": "core_bus"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventHandlerFailed.to_bytes()
        createdError = EventHandlerFailed.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventHandlerFailed)
        assert isinstance(createdError, EventRoutingError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventHandlerFailed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventHandlerFailed.__init_from_bytes__(json.dumps({"busName": "core_bus"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventHandlerFailed.set_target_from_event, self.eventHandlerFailed.set_target_from_instance):
            self.eventHandlerFailed.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventHandlerFailed.targetId == 55
            assert self.eventHandlerFailed.targetClassUuid == sourceEvent.uuid
            assert self.eventHandlerFailed.targetClassName == "CustomEvent"
            assert self.eventHandlerFailed.targetClassId == 12
            assert self.eventHandlerFailed.targetClassCode == 0x120
            assert self.eventHandlerFailed.targetEventId == 77
            assert self.eventHandlerFailed.targetEventType == "customEvent"
            assert self.eventHandlerFailed.targetEventName == "custom triggered"
            assert self.eventHandlerFailed.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventHandlerFailed.targetId == 55
            assert self.eventHandlerFailed.targetEventId == 77

        self.eventHandlerFailed.lock()
        assert self.eventHandlerFailed.set_target_from_event(sourceEvent) == False
        assert self.eventHandlerFailed.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventHandlerFailed.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventHandlerFailed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventHandlerFailed.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventHandlerFailed.targetEventId == 88
        assert self.eventHandlerFailed.targetEventType == "updatedEvent"
        assert self.eventHandlerFailed.targetEventName == "updated name"
        assert self.eventHandlerFailed.targetEventCode == 204
        assert self.eventHandlerFailed.targetId == 43
        assert self.eventHandlerFailed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventHandlerFailed(
            busName="_identity",
            handlerName="_identity",
            routingAction="handle_identity",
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
            eventType="eventRoutingError_identity",
            event="event handler failed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventHandlerFailed_identity",
            description="instance of event handler failed error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventHandlerFailed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event handler failed error_identity",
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
                EventHandlerFailed.__init_from_dict__(instance.to_dict()),
                EventHandlerFailed.__init_from_json__(instance.to_json()),
                EventHandlerFailed.__init_from_bytes__(instance.to_bytes())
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
