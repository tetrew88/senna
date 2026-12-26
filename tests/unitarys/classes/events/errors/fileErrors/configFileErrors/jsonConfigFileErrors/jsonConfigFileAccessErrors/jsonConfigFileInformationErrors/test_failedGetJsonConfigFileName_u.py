"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileName import *

class Test_failedGetJsonConfigFileName_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileName

            attribute:
                failedGetJsonConfigFileName: class to test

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
        self.failedGetJsonConfigFileName = FailedGetJsonConfigFileName(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="jsonConfigFileInformationError",
            event="failed get json config file name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonConfigFileName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonConfigFileName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonConfigFileName, FailedGetJsonConfigFileName)
        assert isinstance(self.failedGetJsonConfigFileName, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileName, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, ClassAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, ClassAccessEvent)
        assert isinstance(self.failedGetJsonConfigFileName, ClassError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileName, ClassEvent)
        assert isinstance(self.failedGetJsonConfigFileName, Error)
        assert isinstance(self.failedGetJsonConfigFileName, Event)
        assert isinstance(self.failedGetJsonConfigFileName, MainClass)
        assert isinstance(self.failedGetJsonConfigFileName, Exception)

        assert self.failedGetJsonConfigFileName.id == 1
        assert self.failedGetJsonConfigFileName.accessorName == "testAccessor"
        assert self.failedGetJsonConfigFileName.accessType == "get"
        assert self.failedGetJsonConfigFileName.targetId == 42
        assert self.failedGetJsonConfigFileName.eventType == "jsonConfigFileInformationError"
        assert self.failedGetJsonConfigFileName.event == "failed get json config file name"
        assert self.failedGetJsonConfigFileName.eventCode == 500
        assert self.failedGetJsonConfigFileName.classType == "FailedGetJsonConfigFileName"
        assert self.failedGetJsonConfigFileName.className == "FailedGetJsonConfigFileName"
        assert self.failedGetJsonConfigFileName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonConfigFileName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed get json config file name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonConfigFileName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonConfigFileName):
            raise defaultErr
        with self.assertRaises(FileInformationError):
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
            FailedGetJsonConfigFileName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonConfigFileName.to_dict()
        createdError = FailedGetJsonConfigFileName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonConfigFileName.to_json()
        createdError = FailedGetJsonConfigFileName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonConfigFileName.to_bytes()
        createdError = FailedGetJsonConfigFileName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonConfigFileName.set_target_from_file, self.failedGetJsonConfigFileName.set_target_from_instance):
            self.failedGetJsonConfigFileName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileName.targetId == 55
            assert self.failedGetJsonConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileName.targetClassName == "CustomFile"
            assert self.failedGetJsonConfigFileName.targetClassId == 12
            assert self.failedGetJsonConfigFileName.targetClassCode == 0x120
            assert self.failedGetJsonConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileName.targetFileName == sourceFile.fileName
            assert self.failedGetJsonConfigFileName.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonConfigFileName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonConfigFileName.targetId == 55
            assert self.failedGetJsonConfigFileName.targetFileSize == sourceFile.fileSize

        self.failedGetJsonConfigFileName.lock()
        assert self.failedGetJsonConfigFileName.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonConfigFileName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonConfigFileName.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonConfigFileName.update({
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
        assert self.failedGetJsonConfigFileName.targetFilePath == "data/updated.json"
        assert self.failedGetJsonConfigFileName.targetFileName == "updated.json"
        assert self.failedGetJsonConfigFileName.targetFileSize == 88
        assert self.failedGetJsonConfigFileName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonConfigFileName.targetId == 43
        assert self.failedGetJsonConfigFileName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonConfigFileName(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get json config file name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileName_identity",
            description="instance of failed get json config file name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json config file name error_identity",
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
                FailedGetJsonConfigFileName.__init_from_dict__(instance.to_dict()),
                FailedGetJsonConfigFileName.__init_from_json__(instance.to_json()),
                FailedGetJsonConfigFileName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonConfigFileName, FileEvent)
        assert isinstance(self.failedGetJsonConfigFileName, FileError)
        assert isinstance(self.failedGetJsonConfigFileName, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileName, FailedGetFileName)
        assert isinstance(self.failedGetJsonConfigFileName, JsonFileEvent)
        assert isinstance(self.failedGetJsonConfigFileName, JsonFileError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileName, FailedGetJsonFileName)
        assert isinstance(self.failedGetJsonConfigFileName, ConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileName, ConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileName, ConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, ConfigFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileName, FailedGetConfigFileName)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileName, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFileName.set_target_from_file, self.failedGetJsonConfigFileName.set_target_from_instance):
            self.failedGetJsonConfigFileName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileName.targetJsonIsValid == True
            assert self.failedGetJsonConfigFileName.targetJsonRootType == "object"
            assert self.failedGetJsonConfigFileName.targetJsonLength == 2

            checksum = self.failedGetJsonConfigFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonConfigFileName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonConfigFileName, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileName, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileName, attrName)
            assert getattr(self.failedGetJsonConfigFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileName.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileName.to_dict() == {}
            assert str(self.failedGetJsonConfigFileName) == "class not conform"

            setattr(self.failedGetJsonConfigFileName, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonConfigFileName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonConfigFileName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileName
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

        for setTarget in (self.failedGetJsonConfigFileName.set_target_from_file, self.failedGetJsonConfigFileName.set_target_from_instance):
            self.failedGetJsonConfigFileName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileName.targetConfigIsValid == True
            assert self.failedGetJsonConfigFileName.targetConfigFormat == "json"
            assert self.failedGetJsonConfigFileName.targetConfigIsComplete == True

            checksum = self.failedGetJsonConfigFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetJsonConfigFileName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetJsonConfigFileName, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileName, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileName, attrName)
            assert getattr(self.failedGetJsonConfigFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileName.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileName.to_dict() == {}
            assert str(self.failedGetJsonConfigFileName) == "class not conform"

            setattr(self.failedGetJsonConfigFileName, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetJsonConfigFileName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetJsonConfigFileName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetJsonConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetJsonConfigFileName.to_dict()
        checksum = self.failedGetJsonConfigFileName.checksum

        assert self.failedGetJsonConfigFileName.update("not_a_dict") == False
        assert self.failedGetJsonConfigFileName.update({"unknownKey": 1}) == False
        assert self.failedGetJsonConfigFileName.from_dict("not_a_dict") == False
        assert self.failedGetJsonConfigFileName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileName.checksum == checksum

        with mock.patch.object(FailedGetJsonFileName, "to_dict", return_value=False):
            assert self.failedGetJsonConfigFileName.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileName, "from_dict", return_value=False):
            assert self.failedGetJsonConfigFileName.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileName, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonConfigFileName.check_attributes_conformity() == False

        self.failedGetJsonConfigFileName.lock()
        assert self.failedGetJsonConfigFileName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileName.from_dict(data) == False