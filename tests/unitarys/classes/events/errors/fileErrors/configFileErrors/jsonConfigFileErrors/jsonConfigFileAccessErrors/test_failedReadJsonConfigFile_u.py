"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedReadJsonConfigFile import *

class Test_failedReadJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedReadJsonConfigFile

            attribute:
                failedReadJsonConfigFile: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedReadJsonConfigFile = FailedReadJsonConfigFile(
            id=1,
            accessorName="testInspector",
            accessType="read",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileAccessError",
            event="failed read json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedReadJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedReadJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedReadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedReadJsonConfigFile, FailedReadJsonConfigFile)
        assert isinstance(self.failedReadJsonConfigFile, FileAccessError)
        assert isinstance(self.failedReadJsonConfigFile, ClassAccessError)
        assert isinstance(self.failedReadJsonConfigFile, ClassAccessEvent)
        assert isinstance(self.failedReadJsonConfigFile, ClassError)
        assert isinstance(self.failedReadJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedReadJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedReadJsonConfigFile, ClassEvent)
        assert isinstance(self.failedReadJsonConfigFile, Error)
        assert isinstance(self.failedReadJsonConfigFile, Event)
        assert isinstance(self.failedReadJsonConfigFile, MainClass)
        assert isinstance(self.failedReadJsonConfigFile, Exception)

        assert self.failedReadJsonConfigFile.id == 1
        assert self.failedReadJsonConfigFile.accessorName == "testInspector"
        assert self.failedReadJsonConfigFile.accessType == "read"
        assert self.failedReadJsonConfigFile.targetId == 42
        assert self.failedReadJsonConfigFile.eventType == "jsonConfigFileAccessError"
        assert self.failedReadJsonConfigFile.event == "failed read json config file"
        assert self.failedReadJsonConfigFile.eventCode == 500
        assert self.failedReadJsonConfigFile.classType == "FailedReadJsonConfigFile"
        assert self.failedReadJsonConfigFile.className == "FailedReadJsonConfigFile"
        assert self.failedReadJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedReadJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileAccessError"
        assert defaultErr.event == "failed read json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedReadJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedReadJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedReadJsonConfigFile.to_dict()
        createdError = FailedReadJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedReadJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "read"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonConfigFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedReadJsonConfigFile.to_json()
        createdError = FailedReadJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedReadJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonConfigFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedReadJsonConfigFile.to_bytes()
        createdError = FailedReadJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedReadJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedReadJsonConfigFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedReadJsonConfigFile.set_target_from_file, self.failedReadJsonConfigFile.set_target_from_instance):
            self.failedReadJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedReadJsonConfigFile.targetId == 55
            assert self.failedReadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedReadJsonConfigFile.targetClassId == 12
            assert self.failedReadJsonConfigFile.targetClassCode == 0x120
            assert self.failedReadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedReadJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedReadJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedReadJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedReadJsonConfigFile.targetId == 55
            assert self.failedReadJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedReadJsonConfigFile.lock()
        assert self.failedReadJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedReadJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedReadJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedReadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedReadJsonConfigFile.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedReadJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedReadJsonConfigFile.targetFileName == "updated.json"
        assert self.failedReadJsonConfigFile.targetFileSize == 88
        assert self.failedReadJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedReadJsonConfigFile.targetId == 43
        assert self.failedReadJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedReadJsonConfigFile(
            accessorName="_identity",
            accessType="read_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            eventType="fileAccessError_identity",
            event="failed read file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedReadFile_identity",
            description="instance of failed read json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedReadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed read json config file error_identity",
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
                FailedReadJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedReadJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedReadJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedReadJsonConfigFile, FileEvent)
        assert isinstance(self.failedReadJsonConfigFile, FileError)
        assert isinstance(self.failedReadJsonConfigFile, FileAccessError)
        assert isinstance(self.failedReadJsonConfigFile, FailedReadFile)
        assert isinstance(self.failedReadJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedReadJsonConfigFile, JsonFileError)
        assert isinstance(self.failedReadJsonConfigFile, JsonFileAccessError)
        assert isinstance(self.failedReadJsonConfigFile, FailedReadJsonFile)
        assert isinstance(self.failedReadJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedReadJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedReadJsonConfigFile, ConfigFileAccessError)
        assert isinstance(self.failedReadJsonConfigFile, FailedReadConfigFile)
        assert isinstance(self.failedReadJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedReadJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedReadJsonConfigFile, JsonConfigFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedReadJsonConfigFile.set_target_from_file, self.failedReadJsonConfigFile.set_target_from_instance):
            self.failedReadJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedReadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedReadJsonConfigFile.targetJsonIsValid == True
            assert self.failedReadJsonConfigFile.targetJsonRootType == "object"
            assert self.failedReadJsonConfigFile.targetJsonLength == 2

            checksum = self.failedReadJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedReadJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedReadJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedReadJsonConfigFile, attrName, newValue)
            assert getattr(self.failedReadJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedReadJsonConfigFile, attrName, badValue)

            assert getattr(self.failedReadJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedReadJsonConfigFile, attrName)
            assert getattr(self.failedReadJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedReadJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedReadJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedReadJsonConfigFile.check_attributes_conformity() == False
            assert self.failedReadJsonConfigFile.to_dict() == {}
            assert str(self.failedReadJsonConfigFile) == "class not conform"

            setattr(self.failedReadJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedReadJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedReadJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedReadJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedReadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedReadJsonConfigFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedReadJsonConfigFile.set_target_from_file, self.failedReadJsonConfigFile.set_target_from_instance):
            self.failedReadJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedReadJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedReadJsonConfigFile.targetConfigIsValid == True
            assert self.failedReadJsonConfigFile.targetConfigFormat == "json"
            assert self.failedReadJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedReadJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedReadJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedReadJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedReadJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedReadJsonConfigFile, attrName, newValue)
            assert getattr(self.failedReadJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedReadJsonConfigFile, attrName, badValue)

            assert getattr(self.failedReadJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedReadJsonConfigFile, attrName)
            assert getattr(self.failedReadJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedReadJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedReadJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedReadJsonConfigFile.check_attributes_conformity() == False
            assert self.failedReadJsonConfigFile.to_dict() == {}
            assert str(self.failedReadJsonConfigFile) == "class not conform"

            setattr(self.failedReadJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedReadJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedReadJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedReadJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedReadJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedReadJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedReadJsonConfigFile.to_dict()
        checksum = self.failedReadJsonConfigFile.checksum

        assert self.failedReadJsonConfigFile.update("not_a_dict") == False
        assert self.failedReadJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedReadJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedReadJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedReadJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedReadJsonFile, "to_dict", return_value=False):
            assert self.failedReadJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedReadJsonFile, "from_dict", return_value=False):
            assert self.failedReadJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedReadJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedReadJsonConfigFile.check_attributes_conformity() == False

        self.failedReadJsonConfigFile.lock()
        assert self.failedReadJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedReadJsonConfigFile.from_dict(data) == False