"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *

class Test_classAccessDenied_u(unittest.TestCase):
    """
        testing class of the ClassAccessDenied

            attribute:
                classAccessDenied: class to test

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
        self.classAccessDenied = ClassAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="class access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ClassAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classAccessDenied, ClassAccessDenied)
        assert isinstance(self.classAccessDenied, ClassAccessError)
        assert isinstance(self.classAccessDenied, ClassAccessEvent)
        assert isinstance(self.classAccessDenied, ClassError)
        assert isinstance(self.classAccessDenied, ClassEvent)
        assert isinstance(self.classAccessDenied, Error)
        assert isinstance(self.classAccessDenied, Event)
        assert isinstance(self.classAccessDenied, MainClass)
        assert isinstance(self.classAccessDenied, Exception)

        assert self.classAccessDenied.id == 1
        assert self.classAccessDenied.accessorName == "unauthorizedActor"
        assert self.classAccessDenied.accessType == "read"
        assert self.classAccessDenied.targetId == 42
        assert self.classAccessDenied.eventType == "classAccessError"
        assert self.classAccessDenied.event == "class access denied"
        assert self.classAccessDenied.eventCode == 403
        assert self.classAccessDenied.eventLevel == 3
        assert self.classAccessDenied.classType == "ClassAccessDenied"
        assert self.classAccessDenied.className == "ClassAccessDenied"
        assert self.classAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "class access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "ClassAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassAccessDenied):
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
            ClassAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            ClassAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            ClassAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classAccessDenied.to_dict()
        createdError = ClassAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassAccessDenied)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classAccessDenied.to_json()
        createdError = ClassAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, ClassAccessDenied)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classAccessDenied.to_bytes()
        createdError = ClassAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassAccessDenied)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))