"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *
from classes.events.errors.error import *

class Test_unknownEvent_u(unittest.TestCase):
    """
        testing class of the UnknownEvent

            attribute:
                unknownEvent: class to test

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
        self.unknownEvent = UnknownEvent(
            id=1,
            eventId=20,
            eventType="unknownEvent",
            event="unknown event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="UnknownEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="UnknownEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["unknownEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.unknownEvent, UnknownEvent)
        assert isinstance(self.unknownEvent, Event)
        assert isinstance(self.unknownEvent, MainClass)
        assert isinstance(self.unknownEvent, Exception)
        assert not isinstance(self.unknownEvent, Error)

        assert self.unknownEvent.id == 1
        assert self.unknownEvent.eventId == 20
        assert self.unknownEvent.eventType == "unknownEvent"
        assert self.unknownEvent.event == "unknown event"
        assert self.unknownEvent.subEvent == "testSubEvent"
        assert self.unknownEvent.eventCode == 404
        assert self.unknownEvent.eventLevel == 1
        assert self.unknownEvent.processed == False
        assert self.unknownEvent.classType == "UnknownEvent"
        assert self.unknownEvent.className == "UnknownEvent"
        assert self.unknownEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = UnknownEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.eventType == "unknownEvent"
        assert defaultEvt.event == "unknown event"
        assert defaultEvt.classType == "UnknownEvent"
        assert defaultEvt.isConform == True
        assert not isinstance(defaultEvt, Error)

        with self.assertRaises(UnknownEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt
        with self.assertRaises(Exception):
            raise defaultEvt

        with self.assertRaises(TypeError):
            UnknownEvent(eventId="bad_int")
        with self.assertRaises(TypeError):
            UnknownEvent(eventType=123)
        with self.assertRaises(TypeError):
            UnknownEvent(processed="not_a_bool")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.unknownEvent.to_dict()
        createdEvent = UnknownEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert not isinstance(createdEvent, Error)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.event == "unknown event"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_dict__({"eventType": "unknownEvent"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.unknownEvent.to_json()
        createdEvent = UnknownEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_json__(json.dumps({"eventType": "unknownEvent"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.unknownEvent.to_bytes()
        createdEvent = UnknownEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_bytes__(json.dumps({"eventType": "unknownEvent"}).encode(BYTES_ENCODING))