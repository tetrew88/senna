"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *

class Test_eventAccessEvent_u(unittest.TestCase):
    """
        testing class of the EventAccessEvent

            attribute:
                eventAccessEvent: class to test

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
                        check_accessorName_conformity
                        check_accessType_conformity
                        check_attributes_conformity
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
        self.eventAccessEvent = EventAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="read",
            targetEventId=100,
            targetEventUuid="target-event-uuid-1234",
            targetEventType="classEvent",
            targetEventName="class created",
            targetEventCode=201,
            eventId=20,
            eventType="eventAccessEvent",
            event="event access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventAccessEvent, EventAccessEvent)
        assert isinstance(self.eventAccessEvent, EventEvent)
        assert isinstance(self.eventAccessEvent, Event)
        assert isinstance(self.eventAccessEvent, MainClass)
        assert isinstance(self.eventAccessEvent, Exception)

        assert self.eventAccessEvent.accessorName == "audit_service"
        assert self.eventAccessEvent.accessType == "read"
        assert self.eventAccessEvent.targetEventId == 100
        assert self.eventAccessEvent.eventType == "eventAccessEvent"
        assert self.eventAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventAccessEvent(readOnly=False)
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "read"
        assert defaultEvt.targetEventId == 0
        assert defaultEvt.eventType == "eventAccessEvent"
        assert defaultEvt.event == "event access event"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventAccessEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            EventAccessEvent(accessType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.eventAccessEvent.accessorName = "monitor_daemon"
        assert self.eventAccessEvent.accessorName == "monitor_daemon"
        with self.assertRaises(TypeError):
            self.eventAccessEvent.accessorName = 123

        self.eventAccessEvent.accessType = "inspect"
        assert self.eventAccessEvent.accessType == "inspect"
        with self.assertRaises(TypeError):
            self.eventAccessEvent.accessType = 123

        self.eventAccessEvent.lock()
        with self.assertRaises(PermissionError):
            self.eventAccessEvent.accessorName = "x"
        with self.assertRaises(PermissionError):
            self.eventAccessEvent.accessType = "x"
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventAccessEvent.to_dict()
        createdEvt = EventAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, EventAccessEvent)
        assert isinstance(createdEvt, EventEvent)
        assert createdEvt.accessorName == "audit_service"
        assert createdEvt.accessType == "read"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = EventAccessEvent.__init_from_json__(self.eventAccessEvent.to_json())
        assert isinstance(createdEvt, EventAccessEvent)
        assert createdEvt.accessorName == "audit_service"
        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = EventAccessEvent.__init_from_bytes__(self.eventAccessEvent.to_bytes())
        assert isinstance(createdEvt, EventAccessEvent)
        assert createdEvt.accessorName == "audit_service"
        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.eventAccessEvent.check_accessorName_conformity() == True
        assert self.eventAccessEvent.check_accessType_conformity() == True
        assert self.eventAccessEvent.check_attributes_conformity() == True

        assert self.eventAccessEvent.update({"accessorName": "security_scanner", "accessType": "verify"}) == True
        assert self.eventAccessEvent.accessorName == "security_scanner"
        assert self.eventAccessEvent.accessType == "verify"
        assert self.eventAccessEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.eventAccessEvent.subEvent == "parentUpdated"

        exported = self.eventAccessEvent.to_dict()
        rebuilt = EventAccessEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.eventAccessEvent
        assert rebuilt.from_dict({"accessorName": "only_one_key"}) == False

        assert "accessorName: security_scanner" in str(self.eventAccessEvent)
        self.eventAccessEvent._accessorName = 123
        assert self.eventAccessEvent.check_accessorName_conformity() == False
        assert self.eventAccessEvent.check_attributes_conformity() == False
        assert str(self.eventAccessEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
            targetEventId=1,
            targetEventUuid="_identity",
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            eventId=1,
            eventType="eventAccessEvent_identity",
            event="event access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventAccessEvent_identity",
            description="instance of event access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event access event_identity",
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
                EventAccessEvent.__init_from_dict__(instance.to_dict()),
                EventAccessEvent.__init_from_json__(instance.to_json()),
                EventAccessEvent.__init_from_bytes__(instance.to_bytes())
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
