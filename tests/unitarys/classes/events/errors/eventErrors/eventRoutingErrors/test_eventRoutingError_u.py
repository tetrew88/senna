"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRoutingError import *

class Test_eventRoutingError_u(unittest.TestCase):
    """
        testing class of the EventRoutingError

            attribute:
                eventRoutingError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventRoutingError = EventRoutingError(
            id=1,
            busName="core_bus",
            handlerName="alert_handler",
            routingAction="route",
            routingReason="bus_timeout",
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
            event="event routing error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventRoutingError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventRoutingError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventRoutingErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventRoutingError, EventRoutingError)
        assert isinstance(self.eventRoutingError, ClassError)
        assert isinstance(self.eventRoutingError, EventRoutingEvent)
        assert isinstance(self.eventRoutingError, EventError)
        assert isinstance(self.eventRoutingError, EventEvent)
        assert isinstance(self.eventRoutingError, ClassEvent)
        assert isinstance(self.eventRoutingError, Error)
        assert isinstance(self.eventRoutingError, Event)
        assert isinstance(self.eventRoutingError, MainClass)
        assert isinstance(self.eventRoutingError, Exception)

        assert self.eventRoutingError.id == 1
        assert self.eventRoutingError.busName == "core_bus"
        assert self.eventRoutingError.handlerName == "alert_handler"
        assert self.eventRoutingError.routingAction == "route"
        assert self.eventRoutingError.routingReason == "bus_timeout"
        assert self.eventRoutingError.targetId == 42
        assert self.eventRoutingError.eventType == "eventRoutingError"
        assert self.eventRoutingError.event == "event routing error"
        assert self.eventRoutingError.eventCode == 500
        assert self.eventRoutingError.classType == "EventRoutingError"
        assert self.eventRoutingError.className == "EventRoutingError"
        assert self.eventRoutingError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventRoutingError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.busName == ""
        assert defaultErr.handlerName == ""
        assert defaultErr.routingAction == ""
        assert defaultErr.routingReason == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventRoutingError"
        assert defaultErr.event == "event routing error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventRoutingError"
        assert defaultErr.isConform == True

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
            EventRoutingError(busName=123)
        with self.assertRaises(TypeError):
            EventRoutingError(handlerName=123)
        with self.assertRaises(TypeError):
            EventRoutingError(routingAction=123)
        with self.assertRaises(TypeError):
            EventRoutingError(routingReason=123)
        with self.assertRaises(TypeError):
            EventRoutingError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventRoutingError.to_dict()
        createdError = EventRoutingError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventRoutingError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventRoutingEvent)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.busName == "core_bus"
        assert createdError.handlerName == "alert_handler"
        assert createdError.routingAction == "route"
        assert createdError.routingReason == "bus_timeout"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventRoutingError.__init_from_dict__({"busName": "core_bus"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventRoutingError.to_json()
        createdError = EventRoutingError.__init_from_json__(validJson)

        assert isinstance(createdError, EventRoutingError)
        assert isinstance(createdError, EventRoutingEvent)
        assert isinstance(createdError, EventError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventRoutingError.__init_from_json__(json.dumps({"busName": "core_bus"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventRoutingError.to_bytes()
        createdError = EventRoutingError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventRoutingError)
        assert isinstance(createdError, EventRoutingEvent)
        assert isinstance(createdError, EventError)
        assert createdError.busName == "core_bus"
        assert createdError.eventType == "eventRoutingError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventRoutingError.__init_from_bytes__(json.dumps({"busName": "core_bus"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventRoutingError.set_target_from_event, self.eventRoutingError.set_target_from_instance):
            self.eventRoutingError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventRoutingError.targetId == 55
            assert self.eventRoutingError.targetClassUuid == sourceEvent.uuid
            assert self.eventRoutingError.targetClassName == "CustomEvent"
            assert self.eventRoutingError.targetClassId == 12
            assert self.eventRoutingError.targetClassCode == 0x120
            assert self.eventRoutingError.targetEventId == 77
            assert self.eventRoutingError.targetEventType == "customEvent"
            assert self.eventRoutingError.targetEventName == "custom triggered"
            assert self.eventRoutingError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventRoutingError.targetId == 55
            assert self.eventRoutingError.targetEventId == 77

        self.eventRoutingError.lock()
        assert self.eventRoutingError.set_target_from_event(sourceEvent) == False
        assert self.eventRoutingError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventRoutingError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventRoutingError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventRoutingError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventRoutingError.targetEventId == 88
        assert self.eventRoutingError.targetEventType == "updatedEvent"
        assert self.eventRoutingError.targetEventName == "updated name"
        assert self.eventRoutingError.targetEventCode == 204
        assert self.eventRoutingError.targetId == 43
        assert self.eventRoutingError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventRoutingError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventRoutingError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventRoutingError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventRoutingError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventRoutingError, attrName, new=badValue):
                assert self.eventRoutingError.check_attributes_conformity() == False
                assert self.eventRoutingError.to_dict() == {}
                assert str(self.eventRoutingError) == "class not conform"

        with patch.object(EventEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventRoutingError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventRoutingError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventRoutingError.to_dict()
        checksum = self.eventRoutingError.checksum

        assert self.eventRoutingError.update(False) == False
        assert self.eventRoutingError.update({"unknownOnly": 123}) == False
        assert self.eventRoutingError.from_dict(False) == False
        assert self.eventRoutingError.from_dict({"bad": "dict"}) == False

        with patch.object(EventEvent, 'from_dict', return_value=False):
            assert self.eventRoutingError.from_dict(data) == False

        with patch.object(EventEvent, 'to_dict', return_value=False):
            assert self.eventRoutingError.to_dict() == {}

        assert self.eventRoutingError.checksum == checksum

        self.eventRoutingError.lock()
        checksum = self.eventRoutingError.checksum
        assert self.eventRoutingError.update({"targetEventId": 999}) == False
        assert self.eventRoutingError.from_dict(data) == False
        assert self.eventRoutingError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventRoutingError(
            busName="_identity",
            handlerName="_identity",
            routingAction="_identity",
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
            event="event routing error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventRoutingError_identity",
            description="instance of event routing error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventRoutingError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event routing error of the core_identity",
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
                EventRoutingError.__init_from_dict__(instance.to_dict()),
                EventRoutingError.__init_from_json__(instance.to_json()),
                EventRoutingError.__init_from_bytes__(instance.to_bytes())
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
