"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedCheckClassChecksum import *

class Test_failedCheckClassChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckClassChecksum

            attribute:
                failedCheckClassChecksum: class to test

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
        self.failedCheckClassChecksum = FailedCheckClassChecksum(
            id=1,
            accessorName="testVerifier",
            accessType="verify",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="failed check class checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckClassChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckClassChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckClassChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckClassChecksum, FailedCheckClassChecksum)
        assert isinstance(self.failedCheckClassChecksum, ClassAccessError)
        assert isinstance(self.failedCheckClassChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckClassChecksum, ClassError)
        assert isinstance(self.failedCheckClassChecksum, ClassEvent)
        assert isinstance(self.failedCheckClassChecksum, Error)
        assert isinstance(self.failedCheckClassChecksum, Event)
        assert isinstance(self.failedCheckClassChecksum, MainClass)
        assert isinstance(self.failedCheckClassChecksum, Exception)

        assert self.failedCheckClassChecksum.id == 1
        assert self.failedCheckClassChecksum.accessorName == "testVerifier"
        assert self.failedCheckClassChecksum.accessType == "verify"
        assert self.failedCheckClassChecksum.targetId == 42
        assert self.failedCheckClassChecksum.eventType == "classAccessError"
        assert self.failedCheckClassChecksum.event == "failed check class checksum"
        assert self.failedCheckClassChecksum.eventCode == 500
        assert self.failedCheckClassChecksum.classType == "FailedCheckClassChecksum"
        assert self.failedCheckClassChecksum.className == "FailedCheckClassChecksum"
        assert self.failedCheckClassChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckClassChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "failed check class checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckClassChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckClassChecksum):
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
            FailedCheckClassChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckClassChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckClassChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckClassChecksum.to_dict()
        createdError = FailedCheckClassChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testVerifier"
        assert createdError.accessType == "verify"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_dict__({"accessorName": "testVerifier"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckClassChecksum.to_json()
        createdError = FailedCheckClassChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_json__(json.dumps({"accessorName": "testVerifier"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckClassChecksum.to_bytes()
        createdError = FailedCheckClassChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassChecksum.__init_from_bytes__(json.dumps({"accessorName": "testVerifier"}).encode(BYTES_ENCODING))