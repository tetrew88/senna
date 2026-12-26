"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import *

class Test_eventRoutingEvent_u(unittest.TestCase):
    """
        testing class of the EventRoutingEvent

            attribute:
                eventRoutingEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    busName
                    handlerName
                    routingAction
                    routingReason

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_busName_conformity
                        check_handlerName_conformity
                        check_routingAction_conformity
                        check_routingReason_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventRoutingEvent = EventRoutingEvent(
            id=1,
            busName="core_bus",
            handlerName="alert_handler",
            routingAction="route",
            routingReason="subscribed_type",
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
            event="event routing event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventRoutingEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventRoutingEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventRoutingEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventRoutingEvent, EventRoutingEvent)
        assert isinstance(self.eventRoutingEvent, EventEvent)
        assert isinstance(self.eventRoutingEvent, ClassEvent)
        assert isinstance(self.eventRoutingEvent, Event)
        assert isinstance(self.eventRoutingEvent, MainClass)
        assert isinstance(self.eventRoutingEvent, Exception)

        assert self.eventRoutingEvent.id == 1
        assert self.eventRoutingEvent.busName == "core_bus"
        assert self.eventRoutingEvent.handlerName == "alert_handler"
        assert self.eventRoutingEvent.routingAction == "route"
        assert self.eventRoutingEvent.routingReason == "subscribed_type"
        assert self.eventRoutingEvent.targetEventId == 100
        assert self.eventRoutingEvent.targetEventType == "systemEvent"
        assert self.eventRoutingEvent.targetEventName == "system boot"
        assert self.eventRoutingEvent.targetEventCode == 201
        assert self.eventRoutingEvent.targetId == 42
        assert self.eventRoutingEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventRoutingEvent.eventType == "eventRoutingEvent"
        assert self.eventRoutingEvent.classType == "EventRoutingEvent"
        assert self.eventRoutingEvent.className == "EventRoutingEvent"
        assert self.eventRoutingEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventRoutingEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.busName == ""
        assert defaultEvent.handlerName == ""
        assert defaultEvent.routingAction == ""
        assert defaultEvent.routingReason == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventRoutingEvent"
        assert defaultEvent.event == "event routing event"
        assert defaultEvent.classType == "EventRoutingEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventRoutingEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventRoutingEvent(busName=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(handlerName=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(routingAction=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(routingReason=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventRoutingEvent.to_dict()
        createdEvent = EventRoutingEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventRoutingEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.busName == validDict["busName"]
        assert createdEvent.handlerName == validDict["handlerName"]
        assert createdEvent.routingAction == validDict["routingAction"]
        assert createdEvent.routingReason == validDict["routingReason"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventRoutingEvent.__init_from_dict__({"busName": "core_bus"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventRoutingEvent.to_json()
        createdEvent = EventRoutingEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventRoutingEvent)
        assert createdEvent.busName == self.eventRoutingEvent.busName
        assert createdEvent.handlerName == self.eventRoutingEvent.handlerName
        assert createdEvent.routingAction == self.eventRoutingEvent.routingAction
        assert createdEvent.routingReason == self.eventRoutingEvent.routingReason
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventRoutingEvent.__init_from_json__(json.dumps({"busName": "core_bus"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventRoutingEvent.to_bytes()
        createdEvent = EventRoutingEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventRoutingEvent)
        assert createdEvent.busName == self.eventRoutingEvent.busName
        assert createdEvent.handlerName == self.eventRoutingEvent.handlerName
        assert createdEvent.routingAction == self.eventRoutingEvent.routingAction
        assert createdEvent.routingReason == self.eventRoutingEvent.routingReason
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventRoutingEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventRoutingEvent.__init_from_bytes__(json.dumps({"busName": "core_bus"}).encode(BYTES_ENCODING))

    ###properties###
    def test_busName(self):
        assert self.eventRoutingEvent.busName == "core_bus"

    def test_busName_setter(self):
        self.eventRoutingEvent.busName = "backup_bus"
        assert self.eventRoutingEvent.busName == "backup_bus"

        self.eventRoutingEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventRoutingEvent.busName = "blocked"
        self.eventRoutingEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventRoutingEvent.busName = 123

    def test_handlerName(self):
        assert self.eventRoutingEvent.handlerName == "alert_handler"

    def test_handlerName_setter(self):
        self.eventRoutingEvent.handlerName = "audit_handler"
        assert self.eventRoutingEvent.handlerName == "audit_handler"

        self.eventRoutingEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventRoutingEvent.handlerName = "blocked"
        self.eventRoutingEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventRoutingEvent.handlerName = 123

    def test_routingAction(self):
        assert self.eventRoutingEvent.routingAction == "route"

    def test_routingAction_setter(self):
        self.eventRoutingEvent.routingAction = "filter"
        assert self.eventRoutingEvent.routingAction == "filter"

        self.eventRoutingEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventRoutingEvent.routingAction = "blocked"
        self.eventRoutingEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventRoutingEvent.routingAction = 123

    def test_routingReason(self):
        assert self.eventRoutingEvent.routingReason == "subscribed_type"

    def test_routingReason_setter(self):
        self.eventRoutingEvent.routingReason = "eventLevel too low"
        assert self.eventRoutingEvent.routingReason == "eventLevel too low"

        self.eventRoutingEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventRoutingEvent.routingReason = "blocked"
        self.eventRoutingEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventRoutingEvent.routingReason = 123

    ###methods###
    """check methods"""
    def test_check_busName_conformity(self):
        assert self.eventRoutingEvent.check_busName_conformity() == True
        with mock.patch.object(self.eventRoutingEvent, "_busName", new=123):
            assert self.eventRoutingEvent.check_busName_conformity() == False

    def test_check_handlerName_conformity(self):
        assert self.eventRoutingEvent.check_handlerName_conformity() == True
        with mock.patch.object(self.eventRoutingEvent, "_handlerName", new=123):
            assert self.eventRoutingEvent.check_handlerName_conformity() == False

    def test_check_routingAction_conformity(self):
        assert self.eventRoutingEvent.check_routingAction_conformity() == True
        with mock.patch.object(self.eventRoutingEvent, "_routingAction", new=123):
            assert self.eventRoutingEvent.check_routingAction_conformity() == False

    def test_check_routingReason_conformity(self):
        assert self.eventRoutingEvent.check_routingReason_conformity() == True
        with mock.patch.object(self.eventRoutingEvent, "_routingReason", new=123):
            assert self.eventRoutingEvent.check_routingReason_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventRoutingEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventRoutingEvent.check_attributes_conformity() == False

        for checkName in ("check_busName_conformity", "check_handlerName_conformity", "check_routingAction_conformity", "check_routingReason_conformity"):
            with patch.object(self.eventRoutingEvent, checkName, return_value=False):
                assert self.eventRoutingEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "busName": "redis_bus",
            "handlerName": "audit_handler",
            "routingAction": "dispatch",
            "routingReason": "manual_choice",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventRoutingEvent.update(updateData) == True
        assert self.eventRoutingEvent.id == 99
        assert self.eventRoutingEvent.busName == "redis_bus"
        assert self.eventRoutingEvent.handlerName == "audit_handler"
        assert self.eventRoutingEvent.routingAction == "dispatch"
        assert self.eventRoutingEvent.routingReason == "manual_choice"
        assert self.eventRoutingEvent.targetId == 88

        assert self.eventRoutingEvent.update(False) == False
        assert self.eventRoutingEvent.update({"unknownOnly": 123}) == False

        self.eventRoutingEvent._readOnly = True
        assert self.eventRoutingEvent.update(updateData) == False
        self.eventRoutingEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventRoutingEvent.to_dict()
        assert data["id"] == 1
        assert data["busName"] == "core_bus"
        assert data["handlerName"] == "alert_handler"
        assert data["routingAction"] == "route"
        assert data["routingReason"] == "subscribed_type"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventRoutingEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventRoutingEvent, 'check_conformity', return_value=False):
            assert self.eventRoutingEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventRoutingEvent.to_dict()
        data["busName"] = "file_bus"
        data["handlerName"] = "audit_handler"
        data["routingAction"] = "dispatch"
        data["routingReason"] = "manual_choice"
        assert self.eventRoutingEvent.from_dict(data) == True
        assert self.eventRoutingEvent.busName == "file_bus"
        assert self.eventRoutingEvent.handlerName == "audit_handler"
        assert self.eventRoutingEvent.routingAction == "dispatch"
        assert self.eventRoutingEvent.routingReason == "manual_choice"

        assert self.eventRoutingEvent.from_dict(False) == False
        assert self.eventRoutingEvent.from_dict({"bad": "dict"}) == False

        self.eventRoutingEvent._readOnly = True
        assert self.eventRoutingEvent.from_dict(data) == False
        self.eventRoutingEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventRoutingEvent)
        assert "id: 1" in strOutput
        assert "busName: core_bus" in strOutput
        assert "handlerName: alert_handler" in strOutput
        assert "routingAction: route" in strOutput
        assert "routingReason: subscribed_type" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventRoutingEvent, 'check_conformity', return_value=False):
            assert str(self.eventRoutingEvent) == "class not conform"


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

        for setTarget in (self.eventRoutingEvent.set_target_from_event, self.eventRoutingEvent.set_target_from_instance):
            self.eventRoutingEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventRoutingEvent.targetId == 55
            assert self.eventRoutingEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventRoutingEvent.targetClassName == "CustomEvent"
            assert self.eventRoutingEvent.targetClassId == 12
            assert self.eventRoutingEvent.targetClassCode == 0x120
            assert self.eventRoutingEvent.targetEventId == 77
            assert self.eventRoutingEvent.targetEventType == "customEvent"
            assert self.eventRoutingEvent.targetEventName == "custom triggered"
            assert self.eventRoutingEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventRoutingEvent.targetId == 55
            assert self.eventRoutingEvent.targetEventId == 77

        self.eventRoutingEvent.lock()
        assert self.eventRoutingEvent.set_target_from_event(sourceEvent) == False
        assert self.eventRoutingEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventRoutingEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventRoutingEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventRoutingEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventRoutingEvent.targetEventId == 88
        assert self.eventRoutingEvent.targetEventType == "updatedEvent"
        assert self.eventRoutingEvent.targetEventName == "updated name"
        assert self.eventRoutingEvent.targetEventCode == 204
        assert self.eventRoutingEvent.targetId == 43
        assert self.eventRoutingEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventRoutingEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventRoutingEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventRoutingEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventRoutingEvent, attrName, new=badValue):
                assert self.eventRoutingEvent.check_attributes_conformity() == False
                assert self.eventRoutingEvent.to_dict() == {}
                assert str(self.eventRoutingEvent) == "class not conform"

        with patch.object(EventEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventRoutingEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventRoutingEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventRoutingEvent(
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
            eventType="eventRoutingEvent_identity",
            event="event routing event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventRoutingEvent_identity",
            description="instance of event routing event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventRoutingEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event routing event_identity",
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
                EventRoutingEvent.__init_from_dict__(instance.to_dict()),
                EventRoutingEvent.__init_from_json__(instance.to_json()),
                EventRoutingEvent.__init_from_bytes__(instance.to_bytes())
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
