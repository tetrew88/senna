"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAttributeNotConform import *

class Test_jsonFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the JsonFileAttributeNotConform

            attribute:
                jsonFileAttributeNotConform: class to test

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
        self.jsonFileAttributeNotConform = JsonFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileError",
            event="json file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileAttributeNotConform",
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
        assert isinstance(self.jsonFileAttributeNotConform, JsonFileAttributeNotConform)
        assert isinstance(self.jsonFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.jsonFileAttributeNotConform, JsonFileError)
        assert isinstance(self.jsonFileAttributeNotConform, JsonFileEvent)
        assert isinstance(self.jsonFileAttributeNotConform, ClassError)
        assert isinstance(self.jsonFileAttributeNotConform, ClassEvent)
        assert isinstance(self.jsonFileAttributeNotConform, Error)
        assert isinstance(self.jsonFileAttributeNotConform, Event)
        assert isinstance(self.jsonFileAttributeNotConform, MainClass)
        assert isinstance(self.jsonFileAttributeNotConform, Exception)

        assert self.jsonFileAttributeNotConform.attributeName == "priority"
        assert self.jsonFileAttributeNotConform.expectedType == "int"
        assert self.jsonFileAttributeNotConform.eventType == "jsonFileError"
        assert self.jsonFileAttributeNotConform.eventCode == 422
        assert self.jsonFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "jsonFileError"
        assert defaultErr.event == "json file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonFileAttributeNotConform.attributeName = "timeToLive"
        assert self.jsonFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.jsonFileAttributeNotConform.attributeName = 123

        self.jsonFileAttributeNotConform.expectedType = "str"
        assert self.jsonFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.jsonFileAttributeNotConform.expectedType = 123

        self.jsonFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.jsonFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.jsonFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileAttributeNotConform.to_dict()
        createdError = JsonFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, JsonFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = JsonFileAttributeNotConform.__init_from_json__(self.jsonFileAttributeNotConform.to_json())
        assert isinstance(createdError, JsonFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = JsonFileAttributeNotConform.__init_from_bytes__(self.jsonFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, JsonFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.jsonFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.jsonFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.jsonFileAttributeNotConform.check_attributes_conformity() == True

        assert self.jsonFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.jsonFileAttributeNotConform.attributeName == "tags"
        assert self.jsonFileAttributeNotConform.expectedType == "list"

        assert self.jsonFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.jsonFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = JsonFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.jsonFileAttributeNotConform)
        self.jsonFileAttributeNotConform._attributeName = 123
        assert self.jsonFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.jsonFileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileAttributeNotConform.set_target_from_file, self.jsonFileAttributeNotConform.set_target_from_instance):
            self.jsonFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAttributeNotConform.targetId == 55
            assert self.jsonFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.jsonFileAttributeNotConform.targetClassId == 12
            assert self.jsonFileAttributeNotConform.targetClassCode == 0x120
            assert self.jsonFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.jsonFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.jsonFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileAttributeNotConform.targetId == 55
            assert self.jsonFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.jsonFileAttributeNotConform.lock()
        assert self.jsonFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.jsonFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileAttributeNotConform.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileAttributeNotConform.targetFilePath == "data/updated.json"
        assert self.jsonFileAttributeNotConform.targetFileName == "updated.json"
        assert self.jsonFileAttributeNotConform.targetFileSize == 88
        assert self.jsonFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileAttributeNotConform.targetId == 43
        assert self.jsonFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileAttributeNotConform, attrName, new=badValue):
                assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonFileAttributeNotConform.to_dict() == {}
                assert str(self.jsonFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileAttributeNotConform)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.jsonFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.jsonFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.jsonFileAttributeNotConform.to_dict()
        checksum = self.jsonFileAttributeNotConform.checksum

        assert self.jsonFileAttributeNotConform.update(False) == False
        assert self.jsonFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.jsonFileAttributeNotConform.from_dict(False) == False

        with patch.object(FileAttributeNotConform, 'from_dict', return_value=False):
            assert self.jsonFileAttributeNotConform.from_dict(data) == False

        with patch.object(FileAttributeNotConform, 'to_dict', return_value=False):
            assert self.jsonFileAttributeNotConform.to_dict() == {}

        assert self.jsonFileAttributeNotConform.checksum == checksum

        self.jsonFileAttributeNotConform.lock()
        checksum = self.jsonFileAttributeNotConform.checksum
        assert self.jsonFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.jsonFileAttributeNotConform.from_dict(data) == False
        assert self.jsonFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of json file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file attribute not conform error_identity",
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
                JsonFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                JsonFileAttributeNotConform.__init_from_json__(instance.to_json()),
                JsonFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileAttributeNotConform, FileEvent)
        assert isinstance(self.jsonFileAttributeNotConform, FileError)
        assert isinstance(self.jsonFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.jsonFileAttributeNotConform, JsonFileEvent)
        assert isinstance(self.jsonFileAttributeNotConform, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileAttributeNotConform.set_target_from_file, self.jsonFileAttributeNotConform.set_target_from_instance):
            self.jsonFileAttributeNotConform.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonFileAttributeNotConform.targetJsonIsValid == True
            assert self.jsonFileAttributeNotConform.targetJsonRootType == "object"
            assert self.jsonFileAttributeNotConform.targetJsonLength == 2

            checksum = self.jsonFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileAttributeNotConform.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileAttributeNotConform()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileAttributeNotConform(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileAttributeNotConform, attrName, newValue)
            assert getattr(self.jsonFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileAttributeNotConform, attrName, badValue)

            assert getattr(self.jsonFileAttributeNotConform, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileAttributeNotConform, attrName)
            assert getattr(self.jsonFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False
            assert self.jsonFileAttributeNotConform.to_dict() == {}
            assert str(self.jsonFileAttributeNotConform) == "class not conform"

            setattr(self.jsonFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.jsonFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileAttributeNotConform.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileAttributeNotConform.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileAttributeNotConform
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileAttributeNotConform.to_dict()
        checksum = self.jsonFileAttributeNotConform.checksum

        assert self.jsonFileAttributeNotConform.update("not_a_dict") == False
        assert self.jsonFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.jsonFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.jsonFileAttributeNotConform.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileAttributeNotConform.checksum == checksum

        with mock.patch.object(FileAttributeNotConform, "to_dict", return_value=False):
            assert self.jsonFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(FileAttributeNotConform, "from_dict", return_value=False):
            assert self.jsonFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(FileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.jsonFileAttributeNotConform.check_attributes_conformity() == False

        self.jsonFileAttributeNotConform.lock()
        assert self.jsonFileAttributeNotConform.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileAttributeNotConform.from_dict(data) == False
