"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRouteNotFound import *

class Test_eventRouteNotFound_u(unittest.TestCase):
    """
        testing class of the EventRouteNotFound

            attribute:
                eventRouteNotFound: class to test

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
        self.eventRouteNotFound = EventRouteNotFound(
            id=1,
            busName="core_bus",
            handlerName="",
            routingAction="route",
            routingReason="no_subscribed_handler",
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
            event="event route not found",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventRouteNotFound",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventRouteNotFound",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventRouteNotFoundTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventRouteNotFound, EventRouteNotFound)
        assert isinstance(self.eventRouteNotFound, EventRoutingError)
        assert isinstance(self.eventRouteNotFound, ClassError)
        assert isinstance(self.eventRouteNotFound, EventRoutingEvent)
        assert isinstance(self.eventRouteNotFound, EventError)
        assert isinstance(self.eventRouteNotFound, EventEvent)
        assert isinstance(self.eventRouteNotFound, ClassEvent)
        assert isinstance(self.eventRouteNotFound, Error)
        assert isinstance(self.eventRouteNotFound, Event)
        assert isinstance(self.eventRouteNotFound, MainClass)
        assert isinstance(self.eventRouteNotFound, Exception)

        assert self.eventRouteNotFound.id == 1
        assert self.eventRouteNotFound.busName == "core_bus"
        assert self.eventRouteNotFound.handlerName == ""
        assert self.eventRouteNotFound.routingAction == "route"
        assert self.eventRouteNotFound.routingReason == "no_subscribed_handler"
        assert self.eventRouteNotFound.targetId == 42
        assert self.eventRouteNotFound.eventType == "eventRoutingError"
        assert self.eventRouteNotFound.event == "event route not found"
        assert self.eventRouteNotFound.eventCode == 404
        assert self.eventRouteNotFound.classType == "EventRouteNotFound"
        assert self.eventRouteNotFound.className == "EventRouteNotFound"
        assert self.eventRouteNotFound.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventRouteNotFound(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.busName == ""
        assert defaultErr.handlerName == ""
        assert defaultErr.routingAction == "route"
        assert defaultErr.routingReason == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventRoutingError"
        assert defaultErr.event == "event route not found"
        assert defaultErr.eventCode == 404
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventRouteNotFound"
        assert defaultErr.isConform == True

        with self.assertRaises(EventRouteNotFound):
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
            EventRouteNotFound(busName=123)
        with self.assertRaises(TypeError):
            EventRouteNotFound(handlerName=123)
        with self.assertRaises(TypeError):
            EventRouteNotFound(routingAction=123)
        with self.assertRaises(TypeError):
            EventRouteNotFound(routingReason=123)
        with self.assertRaises(TypeError):
            EventRouteNotFound(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventRouteNotFound.to_dict()
        createdError = EventRouteNotFound.__init_from_dict__(validDict)

        assert isinstance(createdError, EventRouteNotFound)
        assert isinstance(createdError, EventRoutingError)
        assert isinstance(createdError, EventRoutingEvent)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.busName == "core_bus"
        assert createdError.handlerName == ""
        assert createdError.routingAction == "route"
        assert createdError.routingReason == "no_subscribed_handler"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRouteNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventRouteNotFound.__init_from_dict__({"busName": "core_bus"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventRouteNotFound.to_json()
        createdError = EventRouteNotFound.__init_from_json__(validJson)

        assert isinstance(createdError, EventRouteNotFound)
        assert isinstance(createdError, EventRoutingError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRouteNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventRouteNotFound.__init_from_json__(json.dumps({"busName": "core_bus"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventRouteNotFound.to_bytes()
        createdError = EventRouteNotFound.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventRouteNotFound)
        assert isinstance(createdError, EventRoutingError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRouteNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventRouteNotFound.__init_from_bytes__(json.dumps({"busName": "core_bus"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventRouteNotFound.set_target_from_event, self.eventRouteNotFound.set_target_from_instance):
            self.eventRouteNotFound.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventRouteNotFound.targetId == 55
            assert self.eventRouteNotFound.targetClassUuid == sourceEvent.uuid
            assert self.eventRouteNotFound.targetClassName == "CustomEvent"
            assert self.eventRouteNotFound.targetClassId == 12
            assert self.eventRouteNotFound.targetClassCode == 0x120
            assert self.eventRouteNotFound.targetEventId == 77
            assert self.eventRouteNotFound.targetEventType == "customEvent"
            assert self.eventRouteNotFound.targetEventName == "custom triggered"
            assert self.eventRouteNotFound.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventRouteNotFound.targetId == 55
            assert self.eventRouteNotFound.targetEventId == 77

        self.eventRouteNotFound.lock()
        assert self.eventRouteNotFound.set_target_from_event(sourceEvent) == False
        assert self.eventRouteNotFound.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventRouteNotFound.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventRouteNotFound(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventRouteNotFound.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventRouteNotFound.targetEventId == 88
        assert self.eventRouteNotFound.targetEventType == "updatedEvent"
        assert self.eventRouteNotFound.targetEventName == "updated name"
        assert self.eventRouteNotFound.targetEventCode == 204
        assert self.eventRouteNotFound.targetId == 43
        assert self.eventRouteNotFound.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventRouteNotFound(
            busName="_identity",
            handlerName="_identity",
            routingAction="route_identity",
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
            event="event route not found_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventRouteNotFound_identity",
            description="instance of event route not found error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventRouteNotFound_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event route not found error_identity",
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
                EventRouteNotFound.__init_from_dict__(instance.to_dict()),
                EventRouteNotFound.__init_from_json__(instance.to_json()),
                EventRouteNotFound.__init_from_bytes__(instance.to_bytes())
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
