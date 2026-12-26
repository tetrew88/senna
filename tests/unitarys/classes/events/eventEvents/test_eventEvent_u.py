"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventEvent import *

class Test_eventEvent_u(unittest.TestCase):
    """
        testing class of the EventEvent

            attribute:
                eventEvent: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_targetEventId_conformity
                        check_targetEventUuid_conformity
                        check_targetEventType_conformity
                        check_targetEventName_conformity
                        check_targetEventCode_conformity
                        check_attributes_conformity
                    set methods:
                        set_target_from_event
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.eventEvent = EventEvent(
            id=1,
            targetEventId=100,
            targetEventUuid="target-event-uuid-1234",
            targetEventType="classEvent",
            targetEventName="class created",
            targetEventCode=201,
            eventId=20,
            eventType="eventEvent",
            event="event event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventEvent, EventEvent)
        assert isinstance(self.eventEvent, Event)
        assert isinstance(self.eventEvent, MainClass)
        assert isinstance(self.eventEvent, Exception)

        assert self.eventEvent.targetEventId == 100
        assert self.eventEvent.targetEventUuid == "target-event-uuid-1234"
        assert self.eventEvent.targetEventType == "classEvent"
        assert self.eventEvent.targetEventName == "class created"
        assert self.eventEvent.targetEventCode == 201
        assert self.eventEvent.eventType == "eventEvent"
        assert self.eventEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventEvent(readOnly=False)
        assert defaultEvt.targetEventId == 0
        assert defaultEvt.targetEventUuid == ""
        assert defaultEvt.targetEventType == ""
        assert defaultEvt.targetEventName == ""
        assert defaultEvt.targetEventCode == 0
        assert defaultEvt.eventType == "eventEvent"
        assert defaultEvt.event == "event event"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventEvent(targetEventUuid=123)
        with self.assertRaises(TypeError):
            EventEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventEvent(targetEventCode="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.eventEvent.targetEventId = 200
        assert self.eventEvent.targetEventId == 200
        with self.assertRaises(TypeError):
            self.eventEvent.targetEventId = "bad"

        self.eventEvent.targetEventUuid = "new-uuid"
        assert self.eventEvent.targetEventUuid == "new-uuid"
        with self.assertRaises(TypeError):
            self.eventEvent.targetEventUuid = 123

        self.eventEvent.targetEventType = "error"
        assert self.eventEvent.targetEventType == "error"
        with self.assertRaises(TypeError):
            self.eventEvent.targetEventType = 123

        self.eventEvent.targetEventName = "system error"
        assert self.eventEvent.targetEventName == "system error"
        with self.assertRaises(TypeError):
            self.eventEvent.targetEventName = 123

        self.eventEvent.targetEventCode = 500
        assert self.eventEvent.targetEventCode == 500
        with self.assertRaises(TypeError):
            self.eventEvent.targetEventCode = "bad"

        self.eventEvent.lock()
        for attr, val in [("targetEventId", 1), ("targetEventUuid", "x"), ("targetEventType", "x"), ("targetEventName", "x"), ("targetEventCode", 1)]:
            with self.assertRaises(PermissionError):
                setattr(self.eventEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventEvent.to_dict()
        createdEvt = EventEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, EventEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.targetEventId == 100
        assert createdEvt.targetEventUuid == "target-event-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            EventEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventEvent.__init_from_dict__({"targetEventId": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = EventEvent.__init_from_json__(self.eventEvent.to_json())
        assert isinstance(createdEvt, EventEvent)
        assert createdEvt.targetEventId == 100
        with self.assertRaises(TypeError):
            EventEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = EventEvent.__init_from_bytes__(self.eventEvent.to_bytes())
        assert isinstance(createdEvt, EventEvent)
        assert createdEvt.targetEventId == 100
        with self.assertRaises(TypeError):
            EventEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.eventEvent.check_targetEventId_conformity() == True
        assert self.eventEvent.check_targetEventUuid_conformity() == True
        assert self.eventEvent.check_targetEventType_conformity() == True
        assert self.eventEvent.check_targetEventName_conformity() == True
        assert self.eventEvent.check_targetEventCode_conformity() == True
        assert self.eventEvent.check_attributes_conformity() == True

        sourceEvent = Event(eventId=77, eventType="customEvent", event="custom triggered", eventCode=202, readOnly=False)
        assert self.eventEvent.set_target_from_event(sourceEvent) == True
        assert self.eventEvent.targetEventId == 77
        assert self.eventEvent.targetEventUuid == sourceEvent.uuid
        assert self.eventEvent.targetEventType == "customEvent"
        assert self.eventEvent.targetEventName == "custom triggered"
        assert self.eventEvent.targetEventCode == 202
        assert self.eventEvent.set_target_from_event("not_an_event") == False

        assert self.eventEvent.update({"targetEventId": 88, "targetEventUuid": "u2", "targetEventType": "t2", "targetEventName": "n2", "targetEventCode": 204}) == True
        assert self.eventEvent.targetEventId == 88
        assert self.eventEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.eventEvent.subEvent == "parentUpdated"

        exported = self.eventEvent.to_dict()
        rebuilt = EventEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.eventEvent
        assert rebuilt.from_dict({"targetEventId": 1}) == False

        assert "targetEventId: 88" in str(self.eventEvent)
        self.eventEvent._targetEventId = "invalid"
        assert self.eventEvent.check_targetEventId_conformity() == False
        assert self.eventEvent.check_attributes_conformity() == False
        assert str(self.eventEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventEvent(
            targetEventId=1,
            targetEventUuid="_identity",
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            eventId=1,
            eventType="eventEvent_identity",
            event="event event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventEvent_identity",
            description="instance of event event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event event of the core_identity",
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
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06"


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
                EventEvent.__init_from_dict__(instance.to_dict()),
                EventEvent.__init_from_json__(instance.to_json()),
                EventEvent.__init_from_bytes__(instance.to_bytes())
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
            assert clone.instantiationDatetime == datetime.now()
            assert clone.lastModificationDatetime == datetime.now()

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
