"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *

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
            eventId=10,
            eventType="unknownEvent",
            event="unknown event message",
            subEvent="testSubUnknownEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="UnknownEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=2,
            classCode=0x404,
            className="UnknownEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["unknownTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.unknownEvent, UnknownEvent)
        assert isinstance(self.unknownEvent, Error)
        assert isinstance(self.unknownEvent, Event)
        assert isinstance(self.unknownEvent, MainClass)
        assert isinstance(self.unknownEvent, Exception)

        assert self.unknownEvent.id == 1
        assert self.unknownEvent.eventId == 10
        assert self.unknownEvent.eventType == "unknownEvent"
        assert self.unknownEvent.event == "unknown event message"
        assert self.unknownEvent.subEvent == "testSubUnknownEvent"
        assert self.unknownEvent.eventCode == 404
        assert self.unknownEvent.eventLevel == 2
        assert self.unknownEvent.processed == False
        assert self.unknownEvent.classType == "UnknownEvent"
        assert self.unknownEvent.className == "UnknownEvent"
        assert self.unknownEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultUnknownEvent = UnknownEvent(readOnly=False)
        assert defaultUnknownEvent.id == 0
        assert defaultUnknownEvent.eventId == 0
        assert defaultUnknownEvent.eventType == "unknownEvent"
        assert defaultUnknownEvent.event == "unknown event"
        assert defaultUnknownEvent.classType == "UnknownEvent"
        assert defaultUnknownEvent.className == "UnknownEvent"
        assert defaultUnknownEvent.isConform == True

        with self.assertRaises(UnknownEvent):
            raise defaultUnknownEvent

        with self.assertRaises(Error):
            raise defaultUnknownEvent

        with self.assertRaises(Event):
            raise defaultUnknownEvent

        with self.assertRaises(Exception):
            raise defaultUnknownEvent

        with self.assertRaises(TypeError):
            UnknownEvent(id="bad_int")
        with self.assertRaises(TypeError):
            UnknownEvent(eventId="bad_int")
        with self.assertRaises(TypeError):
            UnknownEvent(eventType=123)
        with self.assertRaises(TypeError):
            UnknownEvent(event=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.unknownEvent.to_dict()
        createdEvent = UnknownEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Error)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.eventId == validDict["eventId"]
        assert createdEvent.eventType == validDict["eventType"]
        assert createdEvent.event == validDict["event"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_dict__({"eventId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.unknownEvent.to_json()
        createdEvent = UnknownEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Error)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == self.unknownEvent.id
        assert createdEvent.eventId == self.unknownEvent.eventId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_json__(json.dumps({"eventId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.unknownEvent.to_bytes()
        createdEvent = UnknownEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Error)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == self.unknownEvent.id
        assert createdEvent.eventId == self.unknownEvent.eventId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_bytes__(json.dumps({"eventId": 1}).encode(BYTES_ENCODING))
