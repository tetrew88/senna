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