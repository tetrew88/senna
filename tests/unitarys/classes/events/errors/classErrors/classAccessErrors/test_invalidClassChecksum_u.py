"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *

class Test_invalidClassChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidClassChecksum

            attribute:
                invalidClassChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
                        check_attributes_conformity
                    verify methods:
                        verify_instance_checksum
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.invalidClassChecksum = InvalidClassChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="invalid class checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidClassChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidClassChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidClassChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidClassChecksum, InvalidClassChecksum)
        assert isinstance(self.invalidClassChecksum, ClassAccessError)
        assert isinstance(self.invalidClassChecksum, ClassAccessEvent)
        assert isinstance(self.invalidClassChecksum, ClassError)
        assert isinstance(self.invalidClassChecksum, ClassEvent)
        assert isinstance(self.invalidClassChecksum, Error)
        assert isinstance(self.invalidClassChecksum, Event)
        assert isinstance(self.invalidClassChecksum, MainClass)
        assert isinstance(self.invalidClassChecksum, Exception)

        assert self.invalidClassChecksum.expectedChecksum == "a" * 64
        assert self.invalidClassChecksum.actualChecksum == "b" * 64
        assert self.invalidClassChecksum.accessType == "verify"
        assert self.invalidClassChecksum.eventType == "classAccessError"
        assert self.invalidClassChecksum.eventCode == 422
        assert self.invalidClassChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidClassChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "invalid class checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidClassChecksum):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidClassChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidClassChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidClassChecksum.expectedChecksum = "c" * 64
        assert self.invalidClassChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidClassChecksum.expectedChecksum = 123

        self.invalidClassChecksum.actualChecksum = "d" * 64
        assert self.invalidClassChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidClassChecksum.actualChecksum = 123

        self.invalidClassChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidClassChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidClassChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidClassChecksum.to_dict()
        createdError = InvalidClassChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidClassChecksum)
        assert isinstance(createdError, ClassAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidClassChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidClassChecksum.__init_from_json__(self.invalidClassChecksum.to_json())
        assert isinstance(createdError, InvalidClassChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidClassChecksum.__init_from_bytes__(self.invalidClassChecksum.to_bytes())
        assert isinstance(createdError, InvalidClassChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidClassChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidClassChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidClassChecksum.check_actualChecksum_conformity() == True
        assert self.invalidClassChecksum.check_attributes_conformity() == True

        target = MainClass(id=99, className="SensorNode", classId=10, classCode=0x100)
        assert self.invalidClassChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidClassChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidClassChecksum.targetId == 99
        assert self.invalidClassChecksum.expectedChecksum == "f" * 64
        assert self.invalidClassChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidClassChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidClassChecksum.expectedChecksum == "1" * 64
        assert self.invalidClassChecksum.actualChecksum == "2" * 64

        assert self.invalidClassChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidClassChecksum.subEvent == "parentUpdated"

        exported = self.invalidClassChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidClassChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidClassChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidClassChecksum)
        self.invalidClassChecksum._expectedChecksum = 123
        assert str(self.invalidClassChecksum) == "class not conform"

