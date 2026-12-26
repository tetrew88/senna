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

    @freeze_time("2001-01-01 01:01:01")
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


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classError_identity",
            event="class attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ClassAttributeNotConform_identity",
            description="instance of class attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class attribute not conform error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                ClassAttributeNotConform.__init_from_dict__(instance.to_dict()),
                ClassAttributeNotConform.__init_from_json__(instance.to_json()),
                ClassAttributeNotConform.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
