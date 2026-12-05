"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.unknownError import *

class Test_unknownError_u(unittest.TestCase):
    """
        testing class of the UnknownError

            attribute:
                unknownError: class to test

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
        self.unknownError = UnknownError(
            id=1,
            eventId=10,
            eventType="unknownError",
            event="unknown error message",
            subEvent="testSubUnknownError",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="UnknownError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=2,
            classCode=0x500,
            className="UnknownError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["unknownErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=3
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.unknownError, UnknownError)
        assert isinstance(self.unknownError, UnknownEvent)
        assert isinstance(self.unknownError, Error)
        assert isinstance(self.unknownError, Event)
        assert isinstance(self.unknownError, MainClass)
        assert isinstance(self.unknownError, Exception)

        assert self.unknownError.id == 1
        assert self.unknownError.eventId == 10
        assert self.unknownError.eventType == "unknownError"
        assert self.unknownError.event == "unknown error message"
        assert self.unknownError.subEvent == "testSubUnknownError"
        assert self.unknownError.eventCode == 500
        assert self.unknownError.eventLevel == 3
        assert self.unknownError.processed == False
        assert self.unknownError.classType == "UnknownError"
        assert self.unknownError.className == "UnknownError"
        assert self.unknownError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultUnknownError = UnknownError(readOnly=False)
        assert defaultUnknownError.id == 0
        assert defaultUnknownError.eventId == 0
        assert defaultUnknownError.eventType == "unknownError"
        assert defaultUnknownError.event == "unknown error"
        assert defaultUnknownError.classType == "UnknownError"
        assert defaultUnknownError.className == "UnknownError"
        assert defaultUnknownError.isConform == True

        with self.assertRaises(UnknownError):
            raise defaultUnknownError

        with self.assertRaises(UnknownEvent):
            raise defaultUnknownError

        with self.assertRaises(Error):
            raise defaultUnknownError

        with self.assertRaises(Event):
            raise defaultUnknownError

        with self.assertRaises(Exception):
            raise defaultUnknownError

        with self.assertRaises(TypeError):
            UnknownError(id="bad_int")
        with self.assertRaises(TypeError):
            UnknownError(eventId="bad_int")
        with self.assertRaises(TypeError):
            UnknownError(eventType=123)
        with self.assertRaises(TypeError):
            UnknownError(event=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.unknownError.to_dict()
        createdError = UnknownError.__init_from_dict__(validDict)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.eventId == validDict["eventId"]
        assert createdError.eventType == validDict["eventType"]
        assert createdError.event == validDict["event"]
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_dict__({"eventId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.unknownError.to_json()
        createdError = UnknownError.__init_from_json__(validJson)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.unknownError.id
        assert createdError.eventId == self.unknownError.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_json__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_json__(json.dumps({"eventId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.unknownError.to_bytes()
        createdError = UnknownError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.unknownError.id
        assert createdError.eventId == self.unknownError.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_bytes__(json.dumps({"eventId": 1}).encode(BYTES_ENCODING))