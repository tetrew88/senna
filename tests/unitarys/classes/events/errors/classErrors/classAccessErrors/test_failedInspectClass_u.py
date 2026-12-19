"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedInspectClass import *

class Test_failedInspectClass_u(unittest.TestCase):
    """
        testing class of the FailedInspectClass

            attribute:
                failedInspectClass: class to test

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
        self.failedInspectClass = FailedInspectClass(
            id=1,
            accessorName="testInspector",
            accessType="inspect",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="failed inspect class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInspectClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInspectClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInspectClass, FailedInspectClass)
        assert isinstance(self.failedInspectClass, ClassAccessError)
        assert isinstance(self.failedInspectClass, ClassAccessEvent)
        assert isinstance(self.failedInspectClass, ClassError)
        assert isinstance(self.failedInspectClass, ClassEvent)
        assert isinstance(self.failedInspectClass, Error)
        assert isinstance(self.failedInspectClass, Event)
        assert isinstance(self.failedInspectClass, MainClass)
        assert isinstance(self.failedInspectClass, Exception)

        assert self.failedInspectClass.id == 1
        assert self.failedInspectClass.accessorName == "testInspector"
        assert self.failedInspectClass.accessType == "inspect"
        assert self.failedInspectClass.targetId == 42
        assert self.failedInspectClass.eventType == "classAccessError"
        assert self.failedInspectClass.event == "failed inspect class"
        assert self.failedInspectClass.eventCode == 500
        assert self.failedInspectClass.classType == "FailedInspectClass"
        assert self.failedInspectClass.className == "FailedInspectClass"
        assert self.failedInspectClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInspectClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "inspect"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "failed inspect class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInspectClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInspectClass):
            raise defaultErr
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
            FailedInspectClass(accessorName=123)
        with self.assertRaises(TypeError):
            FailedInspectClass(accessType=123)
        with self.assertRaises(TypeError):
            FailedInspectClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInspectClass.to_dict()
        createdError = FailedInspectClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInspectClass)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectClass.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInspectClass.to_json()
        createdError = FailedInspectClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInspectClass)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectClass.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInspectClass.to_bytes()
        createdError = FailedInspectClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInspectClass)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectClass.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))
