"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *

class Test_classAccessError_u(unittest.TestCase):
    """
        testing class of the ClassAccessError

            attribute:
                classAccessError: class to test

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
        self.classAccessError = ClassAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="class access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classAccessError, ClassAccessError)
        assert isinstance(self.classAccessError, ClassAccessEvent)
        assert isinstance(self.classAccessError, ClassError)
        assert isinstance(self.classAccessError, ClassEvent)
        assert isinstance(self.classAccessError, Error)
        assert isinstance(self.classAccessError, Event)
        assert isinstance(self.classAccessError, MainClass)
        assert isinstance(self.classAccessError, Exception)

        assert self.classAccessError.id == 1
        assert self.classAccessError.accessorName == "testAccessor"
        assert self.classAccessError.accessType == "inspect"
        assert self.classAccessError.targetId == 42
        assert self.classAccessError.eventType == "classAccessError"
        assert self.classAccessError.event == "class access error"
        assert self.classAccessError.eventCode == 403
        assert self.classAccessError.classType == "ClassAccessError"
        assert self.classAccessError.className == "ClassAccessError"
        assert self.classAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "class access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            ClassAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            ClassAccessError(accessType=123)
        with self.assertRaises(TypeError):
            ClassAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classAccessError.to_dict()
        createdError = ClassAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classAccessError.to_json()
        createdError = ClassAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classAccessError.to_bytes()
        createdError = ClassAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))