"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.error import *

class Test_error_u(unittest.TestCase):
    """
        testing class of the Error

            attribute:
                error: class to test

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
        self.error = Error(
            id=1,
            eventId=10,
            eventType="testErrorType",
            event="test error message",
            subEvent="testSubError",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="Error",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=2,
            classCode=0x50,
            className="Error",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["errorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=3
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.error, Error)
        assert isinstance(self.error, Event)
        assert isinstance(self.error, MainClass)
        assert isinstance(self.error, Exception)

        assert self.error.id == 1
        assert self.error.eventId == 10
        assert self.error.eventType == "testErrorType"
        assert self.error.event == "test error message"
        assert self.error.subEvent == "testSubError"
        assert self.error.eventCode == 500
        assert self.error.eventLevel == 3
        assert self.error.processed == False
        assert self.error.classType == "Error"
        assert self.error.className == "Error"
        assert self.error.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultError = Error(readOnly=False)
        assert defaultError.id == 0
        assert defaultError.eventId == 0
        assert defaultError.eventType == "error"
        assert defaultError.event == "error"
        assert defaultError.classType == "Error"
        assert defaultError.className == "Error"
        assert defaultError.isConform == True

        with self.assertRaises(Error):
            raise defaultError

        with self.assertRaises(Event):
            raise defaultError

        with self.assertRaises(Exception):
            raise defaultError

        with self.assertRaises(TypeError):
            Error(id="bad_int")
        with self.assertRaises(TypeError):
            Error(eventId="bad_int")
        with self.assertRaises(TypeError):
            Error(eventType=123)
        with self.assertRaises(TypeError):
            Error(event=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.error.to_dict()
        createdError = Error.__init_from_dict__(validDict)

        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.eventId == validDict["eventId"]
        assert createdError.eventType == validDict["eventType"]
        assert createdError.event == validDict["event"]
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            Error.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            Error.__init_from_dict__({"eventId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.error.to_json()
        createdError = Error.__init_from_json__(validJson)

        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.error.id
        assert createdError.eventId == self.error.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            Error.__init_from_json__(False)

        with self.assertRaises(KeyError):
            Error.__init_from_json__(json.dumps({"eventId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.error.to_bytes()
        createdError = Error.__init_from_bytes__(validBytes)

        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.error.id
        assert createdError.eventId == self.error.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            Error.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            Error.__init_from_bytes__(json.dumps({"eventId": 1}).encode(BYTES_ENCODING))