"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.jsonFileTagsError import *

class Test_jsonFileTagsError_u(unittest.TestCase):
    """
        testing class of the JsonFileTagsError

            attribute:
                jsonFileTagsError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileTagsError = JsonFileTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="jsonFileTagsError",
            event="json file tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTagsError, JsonFileTagsError)
        assert isinstance(self.jsonFileTagsError, ClassTagsError)
        assert isinstance(self.jsonFileTagsError, ClassTagsEvent)
        assert isinstance(self.jsonFileTagsError, ClassError)
        assert isinstance(self.jsonFileTagsError, JsonFileError)
        assert isinstance(self.jsonFileTagsError, JsonFileEvent)
        assert isinstance(self.jsonFileTagsError, ClassEvent)
        assert isinstance(self.jsonFileTagsError, Error)
        assert isinstance(self.jsonFileTagsError, Event)
        assert isinstance(self.jsonFileTagsError, MainClass)
        assert isinstance(self.jsonFileTagsError, Exception)

        assert self.jsonFileTagsError.id == 1
        assert self.jsonFileTagsError.tagAction == "add"
        assert self.jsonFileTagsError.targetTag == "critical"
        assert self.jsonFileTagsError.targetId == 42
        assert self.jsonFileTagsError.eventType == "jsonFileTagsError"
        assert self.jsonFileTagsError.event == "json file tags error"
        assert self.jsonFileTagsError.eventCode == 500
        assert self.jsonFileTagsError.classType == "JsonFileTagsError"
        assert self.jsonFileTagsError.className == "JsonFileTagsError"
        assert self.jsonFileTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileTagsError"
        assert defaultErr.event == "json file tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonFileTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTagsError.to_dict()
        createdError = JsonFileTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTagsError.to_json()
        createdError = JsonFileTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileTagsError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTagsError.to_bytes()
        createdError = JsonFileTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileTagsError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileTagsError.set_target_from_file, self.jsonFileTagsError.set_target_from_instance):
            self.jsonFileTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsError.targetId == 55
            assert self.jsonFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsError.targetClassName == "CustomFile"
            assert self.jsonFileTagsError.targetClassId == 12
            assert self.jsonFileTagsError.targetClassCode == 0x120
            assert self.jsonFileTagsError.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsError.targetFileName == sourceFile.fileName
            assert self.jsonFileTagsError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTagsError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTagsError.targetId == 55
            assert self.jsonFileTagsError.targetFileSize == sourceFile.fileSize

        self.jsonFileTagsError.lock()
        assert self.jsonFileTagsError.set_target_from_file(sourceFile) == False
        assert self.jsonFileTagsError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTagsError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTagsError.update({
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
        assert self.jsonFileTagsError.targetFilePath == "data/updated.json"
        assert self.jsonFileTagsError.targetFileName == "updated.json"
        assert self.jsonFileTagsError.targetFileSize == 88
        assert self.jsonFileTagsError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTagsError.targetId == 43
        assert self.jsonFileTagsError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileTagsError, attrName, new=badValue):
                assert self.jsonFileTagsError.check_attributes_conformity() == False
                assert self.jsonFileTagsError.to_dict() == {}
                assert str(self.jsonFileTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileTagsError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileTagsError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonFileTagsError.to_dict()
        checksum = self.jsonFileTagsError.checksum

        assert self.jsonFileTagsError.update(False) == False
        assert self.jsonFileTagsError.update({"unknownOnly": 123}) == False
        assert self.jsonFileTagsError.from_dict(False) == False
        assert self.jsonFileTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(FileTagsError, 'from_dict', return_value=False):
            assert self.jsonFileTagsError.from_dict(data) == False

        with patch.object(FileTagsError, 'to_dict', return_value=False):
            assert self.jsonFileTagsError.to_dict() == {}

        assert self.jsonFileTagsError.checksum == checksum

        self.jsonFileTagsError.lock()
        checksum = self.jsonFileTagsError.checksum
        assert self.jsonFileTagsError.update({"targetFileSize": 999}) == False
        assert self.jsonFileTagsError.from_dict(data) == False
        assert self.jsonFileTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsError_identity",
            event="json file tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileTagsError_identity",
            description="instance of json file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file tags error of the core_identity",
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
                JsonFileTagsError.__init_from_dict__(instance.to_dict()),
                JsonFileTagsError.__init_from_json__(instance.to_json()),
                JsonFileTagsError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTagsError, FileEvent)
        assert isinstance(self.jsonFileTagsError, FileError)
        assert isinstance(self.jsonFileTagsError, FileTagsError)
        assert isinstance(self.jsonFileTagsError, JsonFileEvent)
        assert isinstance(self.jsonFileTagsError, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTagsError.set_target_from_file, self.jsonFileTagsError.set_target_from_instance):
            self.jsonFileTagsError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsError.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsError.targetJsonIsValid == True
            assert self.jsonFileTagsError.targetJsonRootType == "object"
            assert self.jsonFileTagsError.targetJsonLength == 2

            checksum = self.jsonFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTagsError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTagsError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTagsError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTagsError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTagsError, attrName, newValue)
            assert getattr(self.jsonFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTagsError, attrName, badValue)

            assert getattr(self.jsonFileTagsError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTagsError, attrName)
            assert getattr(self.jsonFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTagsError.check_attributes_conformity() == False
            assert self.jsonFileTagsError.to_dict() == {}
            assert str(self.jsonFileTagsError) == "class not conform"

            setattr(self.jsonFileTagsError, f"_{attrName}", goodValue)
            assert self.jsonFileTagsError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTagsError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTagsError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTagsError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTagsError.to_dict()
        checksum = self.jsonFileTagsError.checksum

        assert self.jsonFileTagsError.update("not_a_dict") == False
        assert self.jsonFileTagsError.update({"unknownKey": 1}) == False
        assert self.jsonFileTagsError.from_dict("not_a_dict") == False
        assert self.jsonFileTagsError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsError.checksum == checksum

        with mock.patch.object(FileTagsError, "to_dict", return_value=False):
            assert self.jsonFileTagsError.to_dict() == {}
        with mock.patch.object(FileTagsError, "from_dict", return_value=False):
            assert self.jsonFileTagsError.from_dict(data) == False
        with mock.patch.object(FileTagsError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTagsError.check_attributes_conformity() == False

        self.jsonFileTagsError.lock()
        assert self.jsonFileTagsError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsError.from_dict(data) == False
