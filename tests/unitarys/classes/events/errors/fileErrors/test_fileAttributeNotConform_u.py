"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileAttributeNotConform import *

class Test_fileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the FileAttributeNotConform

            attribute:
                fileAttributeNotConform: class to test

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

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileAttributeNotConform = FileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileError",
            event="file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.fileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.fileAttributeNotConform, FileError)
        assert isinstance(self.fileAttributeNotConform, FileEvent)
        assert isinstance(self.fileAttributeNotConform, ClassError)
        assert isinstance(self.fileAttributeNotConform, ClassEvent)
        assert isinstance(self.fileAttributeNotConform, Error)
        assert isinstance(self.fileAttributeNotConform, Event)
        assert isinstance(self.fileAttributeNotConform, MainClass)
        assert isinstance(self.fileAttributeNotConform, Exception)

        assert self.fileAttributeNotConform.attributeName == "priority"
        assert self.fileAttributeNotConform.expectedType == "int"
        assert self.fileAttributeNotConform.eventType == "fileError"
        assert self.fileAttributeNotConform.eventCode == 422
        assert self.fileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "fileError"
        assert defaultErr.event == "file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(FileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            FileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            FileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.fileAttributeNotConform.attributeName = "timeToLive"
        assert self.fileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.fileAttributeNotConform.attributeName = 123

        self.fileAttributeNotConform.expectedType = "str"
        assert self.fileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.fileAttributeNotConform.expectedType = 123

        self.fileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.fileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.fileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileAttributeNotConform.to_dict()
        createdError = FileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, FileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, FileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = FileAttributeNotConform.__init_from_json__(self.fileAttributeNotConform.to_json())
        assert isinstance(createdError, FileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            FileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = FileAttributeNotConform.__init_from_bytes__(self.fileAttributeNotConform.to_bytes())
        assert isinstance(createdError, FileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            FileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.fileAttributeNotConform.check_attributeName_conformity() == True
        assert self.fileAttributeNotConform.check_expectedType_conformity() == True
        assert self.fileAttributeNotConform.check_attributes_conformity() == True

        assert self.fileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.fileAttributeNotConform.attributeName == "tags"
        assert self.fileAttributeNotConform.expectedType == "list"

        assert self.fileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.fileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.fileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = FileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.fileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.fileAttributeNotConform)
        self.fileAttributeNotConform._attributeName = 123
        assert self.fileAttributeNotConform.check_attributeName_conformity() == False
        assert self.fileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.fileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileAttributeNotConform.set_target_from_file, self.fileAttributeNotConform.set_target_from_instance):
            self.fileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileAttributeNotConform.targetId == 55
            assert self.fileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.fileAttributeNotConform.targetClassName == "CustomFile"
            assert self.fileAttributeNotConform.targetClassId == 12
            assert self.fileAttributeNotConform.targetClassCode == 0x120
            assert self.fileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.fileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.fileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.fileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileAttributeNotConform.targetId == 55
            assert self.fileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.fileAttributeNotConform.lock()
        assert self.fileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.fileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileAttributeNotConform.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileAttributeNotConform.targetFilePath == "data/updated.txt"
        assert self.fileAttributeNotConform.targetFileName == "updated.txt"
        assert self.fileAttributeNotConform.targetFileSize == 88
        assert self.fileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileAttributeNotConform.targetId == 43
        assert self.fileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            FileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileAttributeNotConform, attrName, new=badValue):
                assert self.fileAttributeNotConform.check_attributes_conformity() == False
                assert self.fileAttributeNotConform.to_dict() == {}
                assert str(self.fileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.fileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileAttributeNotConform)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.fileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.fileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.fileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.fileAttributeNotConform.check_attributes_conformity() == False
                assert self.fileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.fileAttributeNotConform.to_dict()
        checksum = self.fileAttributeNotConform.checksum

        assert self.fileAttributeNotConform.update(False) == False
        assert self.fileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.fileAttributeNotConform.from_dict(False) == False

        with patch.object(ClassAttributeNotConform, 'from_dict', return_value=False):
            assert self.fileAttributeNotConform.from_dict(data) == False

        with patch.object(ClassAttributeNotConform, 'to_dict', return_value=False):
            assert self.fileAttributeNotConform.to_dict() == {}

        assert self.fileAttributeNotConform.checksum == checksum

        self.fileAttributeNotConform.lock()
        checksum = self.fileAttributeNotConform.checksum
        assert self.fileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.fileAttributeNotConform.from_dict(data) == False
        assert self.fileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileError_identity",
            event="file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file attribute not conform error_identity",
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
                FileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                FileAttributeNotConform.__init_from_json__(instance.to_json()),
                FileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
