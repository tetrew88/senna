"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *

class Test_classAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the ClassAttributeNotConform

            attribute:
                classAttributeNotConform: class to test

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
                        check_attributeName_conformity
                        check_expectedType_conformity
                        check_attributes_conformity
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
        self.classAttributeNotConform = ClassAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classError",
            event="class attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.classAttributeNotConform, ClassError)
        assert isinstance(self.classAttributeNotConform, ClassEvent)
        assert isinstance(self.classAttributeNotConform, Error)
        assert isinstance(self.classAttributeNotConform, Event)
        assert isinstance(self.classAttributeNotConform, MainClass)
        assert isinstance(self.classAttributeNotConform, Exception)

        assert self.classAttributeNotConform.attributeName == "priority"
        assert self.classAttributeNotConform.expectedType == "int"
        assert self.classAttributeNotConform.eventType == "classError"
        assert self.classAttributeNotConform.eventCode == 422
        assert self.classAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "classError"
        assert defaultErr.event == "class attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            ClassAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            ClassAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.classAttributeNotConform.attributeName = "timeToLive"
        assert self.classAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.classAttributeNotConform.attributeName = 123

        self.classAttributeNotConform.expectedType = "str"
        assert self.classAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.classAttributeNotConform.expectedType = 123

        self.classAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.classAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.classAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classAttributeNotConform.to_dict()
        createdError = ClassAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, ClassError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = ClassAttributeNotConform.__init_from_json__(self.classAttributeNotConform.to_json())
        assert isinstance(createdError, ClassAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ClassAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = ClassAttributeNotConform.__init_from_bytes__(self.classAttributeNotConform.to_bytes())
        assert isinstance(createdError, ClassAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ClassAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.classAttributeNotConform.check_attributeName_conformity() == True
        assert self.classAttributeNotConform.check_expectedType_conformity() == True
        assert self.classAttributeNotConform.check_attributes_conformity() == True

        assert self.classAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.classAttributeNotConform.attributeName == "tags"
        assert self.classAttributeNotConform.expectedType == "list"

        assert self.classAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.classAttributeNotConform.subEvent == "parentUpdated"

        exported = self.classAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = ClassAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.classAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.classAttributeNotConform)
        self.classAttributeNotConform._attributeName = 123
        assert self.classAttributeNotConform.check_attributeName_conformity() == False
        assert self.classAttributeNotConform.check_attributes_conformity() == False
        assert str(self.classAttributeNotConform) == "class not conform"
