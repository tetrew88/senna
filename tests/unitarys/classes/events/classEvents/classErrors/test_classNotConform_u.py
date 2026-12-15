"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classNotConform import *

class Test_classNotConform_u(unittest.TestCase):
    """
        testing class of the ClassNotConform

            attribute:
                classNotConform: class to test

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
        self.classNotConform = ClassNotConform(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classError",
            event="class not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ClassNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classNotConform, ClassNotConform)
        assert isinstance(self.classNotConform, ClassError)
        assert isinstance(self.classNotConform, ClassEvent)
        assert isinstance(self.classNotConform, Error)
        assert isinstance(self.classNotConform, Event)
        assert isinstance(self.classNotConform, MainClass)
        assert isinstance(self.classNotConform, Exception)

        assert self.classNotConform.id == 1
        assert self.classNotConform.targetId == 42
        assert self.classNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.classNotConform.eventType == "classError"
        assert self.classNotConform.event == "class not conform"
        assert self.classNotConform.eventCode == 422
        assert self.classNotConform.classType == "ClassNotConform"
        assert self.classNotConform.className == "ClassNotConform"
        assert self.classNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classError"
        assert defaultErr.event == "class not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "ClassNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ClassNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classNotConform.to_dict()
        createdError = ClassNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "classError"
        assert createdError.event == "class not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classNotConform.to_json()
        createdError = ClassNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classNotConform.to_bytes()
        createdError = ClassNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
