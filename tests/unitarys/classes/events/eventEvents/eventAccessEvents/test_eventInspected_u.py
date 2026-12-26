"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventInspected import *

class Test_eventInspected_u(unittest.TestCase):
    """
        testing class of the EventInspected

            attribute:
                eventInspected: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.eventInspected = EventInspected(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetEventId=100,
            targetEventUuid="target-event-uuid-1234",
            targetEventType="classEvent",
            targetEventName="class created",
            targetEventCode=201,
            eventId=20,
            eventType="eventAccessEvent",
            event="event inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventInspected, EventInspected)
        assert isinstance(self.eventInspected, EventAccessEvent)
        assert isinstance(self.eventInspected, EventEvent)
        assert isinstance(self.eventInspected, Event)
        assert isinstance(self.eventInspected, MainClass)
        assert isinstance(self.eventInspected, Exception)

        assert self.eventInspected.accessorName == "audit_service"
        assert self.eventInspected.accessType == "inspect"
        assert self.eventInspected.targetEventId == 100
        assert self.eventInspected.eventType == "eventAccessEvent"
        assert self.eventInspected.event == "event inspected"
        assert self.eventInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventInspected(readOnly=False)
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetEventId == 0
        assert defaultEvt.eventType == "eventAccessEvent"
        assert defaultEvt.event == "event inspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventInspected):
            raise defaultEvt
        with self.assertRaises(EventAccessEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventInspected(accessorName=123)
        with self.assertRaises(TypeError):
            EventInspected(accessType=123)
        with self.assertRaises(TypeError):
            EventInspected(targetEventId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventInspected.to_dict()
        createdEvt = EventInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvt, EventInspected)
        assert isinstance(createdEvt, EventAccessEvent)
        assert isinstance(createdEvt, EventEvent)
        assert createdEvt.accessorName == "audit_service"
        assert createdEvt.accessType == "inspect"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            EventInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventInspected.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = EventInspected.__init_from_json__(self.eventInspected.to_json())
        assert isinstance(createdEvt, EventInspected)
        assert createdEvt.accessorName == "audit_service"
        with self.assertRaises(TypeError):
            EventInspected.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = EventInspected.__init_from_bytes__(self.eventInspected.to_bytes())
        assert isinstance(createdEvt, EventInspected)
        assert createdEvt.accessorName == "audit_service"
        with self.assertRaises(TypeError):
            EventInspected.__init_from_bytes__(False)


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventInspected(
            accessorName="_identity",
            accessType="inspect_identity",
            targetEventId=1,
            targetEventUuid="_identity",
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            eventId=1,
            eventType="eventAccessEvent_identity",
            event="event inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventInspected_identity",
            description="instance of event inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event inspected event_identity",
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
                EventInspected.__init_from_dict__(instance.to_dict()),
                EventInspected.__init_from_json__(instance.to_json()),
                EventInspected.__init_from_bytes__(instance.to_bytes())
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
