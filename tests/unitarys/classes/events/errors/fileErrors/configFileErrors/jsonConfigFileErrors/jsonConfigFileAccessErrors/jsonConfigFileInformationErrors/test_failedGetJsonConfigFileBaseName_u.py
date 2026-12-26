"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileBaseName import *

class Test_failedGetJsonConfigFileBaseName_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileBaseName

            attribute:
                failedGetJsonConfigFileBaseName: class to test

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
        self.failedGetJsonConfigFileBaseName = FailedGetJsonConfigFileBaseName(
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
            event="failed get json config file base name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonConfigFileBaseName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonConfigFileBaseName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileBaseNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonConfigFileBaseName, FailedGetJsonConfigFileBaseName)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ClassAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ClassAccessEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ClassError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ClassEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, Error)
        assert isinstance(self.failedGetJsonConfigFileBaseName, Event)
        assert isinstance(self.failedGetJsonConfigFileBaseName, MainClass)
        assert isinstance(self.failedGetJsonConfigFileBaseName, Exception)

        assert self.failedGetJsonConfigFileBaseName.id == 1
        assert self.failedGetJsonConfigFileBaseName.accessorName == "testAccessor"
        assert self.failedGetJsonConfigFileBaseName.accessType == "get"
        assert self.failedGetJsonConfigFileBaseName.targetId == 42
        assert self.failedGetJsonConfigFileBaseName.eventType == "jsonConfigFileInformationError"
        assert self.failedGetJsonConfigFileBaseName.event == "failed get json config file base name"
        assert self.failedGetJsonConfigFileBaseName.eventCode == 500
        assert self.failedGetJsonConfigFileBaseName.classType == "FailedGetJsonConfigFileBaseName"
        assert self.failedGetJsonConfigFileBaseName.className == "FailedGetJsonConfigFileBaseName"
        assert self.failedGetJsonConfigFileBaseName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonConfigFileBaseName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed get json config file base name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonConfigFileBaseName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonConfigFileBaseName):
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
            FailedGetJsonConfigFileBaseName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonConfigFileBaseName.to_dict()
        createdError = FailedGetJsonConfigFileBaseName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonConfigFileBaseName)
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
            FailedGetJsonConfigFileBaseName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileBaseName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonConfigFileBaseName.to_json()
        createdError = FailedGetJsonConfigFileBaseName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileBaseName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonConfigFileBaseName.to_bytes()
        createdError = FailedGetJsonConfigFileBaseName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonConfigFileBaseName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonConfigFileBaseName.set_target_from_file, self.failedGetJsonConfigFileBaseName.set_target_from_instance):
            self.failedGetJsonConfigFileBaseName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileBaseName.targetId == 55
            assert self.failedGetJsonConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileBaseName.targetClassName == "CustomFile"
            assert self.failedGetJsonConfigFileBaseName.targetClassId == 12
            assert self.failedGetJsonConfigFileBaseName.targetClassCode == 0x120
            assert self.failedGetJsonConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileBaseName.targetFileName == sourceFile.fileName
            assert self.failedGetJsonConfigFileBaseName.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonConfigFileBaseName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonConfigFileBaseName.targetId == 55
            assert self.failedGetJsonConfigFileBaseName.targetFileSize == sourceFile.fileSize

        self.failedGetJsonConfigFileBaseName.lock()
        assert self.failedGetJsonConfigFileBaseName.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonConfigFileBaseName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonConfigFileBaseName.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonConfigFileBaseName.update({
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
        assert self.failedGetJsonConfigFileBaseName.targetFilePath == "data/updated.json"
        assert self.failedGetJsonConfigFileBaseName.targetFileName == "updated.json"
        assert self.failedGetJsonConfigFileBaseName.targetFileSize == 88
        assert self.failedGetJsonConfigFileBaseName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonConfigFileBaseName.targetId == 43
        assert self.failedGetJsonConfigFileBaseName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonConfigFileBaseName(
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
            event="failed get json config file base name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileBaseName_identity",
            description="instance of failed get json config file base name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileBaseName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json config file base name error_identity",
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
                FailedGetJsonConfigFileBaseName.__init_from_dict__(instance.to_dict()),
                FailedGetJsonConfigFileBaseName.__init_from_json__(instance.to_json()),
                FailedGetJsonConfigFileBaseName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FailedGetFileBaseName)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonFileEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonFileError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FailedGetJsonFileBaseName)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, ConfigFileInformationError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, FailedGetConfigFileBaseName)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileEvent)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileAccessError)
        assert isinstance(self.failedGetJsonConfigFileBaseName, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonConfigFileBaseName.set_target_from_file, self.failedGetJsonConfigFileBaseName.set_target_from_instance):
            self.failedGetJsonConfigFileBaseName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileBaseName.targetJsonIsValid == True
            assert self.failedGetJsonConfigFileBaseName.targetJsonRootType == "object"
            assert self.failedGetJsonConfigFileBaseName.targetJsonLength == 2

            checksum = self.failedGetJsonConfigFileBaseName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileBaseName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonConfigFileBaseName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonConfigFileBaseName, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileBaseName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileBaseName, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileBaseName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileBaseName, attrName)
            assert getattr(self.failedGetJsonConfigFileBaseName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileBaseName, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileBaseName, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileBaseName.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileBaseName.to_dict() == {}
            assert str(self.failedGetJsonConfigFileBaseName) == "class not conform"

            setattr(self.failedGetJsonConfigFileBaseName, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileBaseName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonConfigFileBaseName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonConfigFileBaseName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileBaseName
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

        for setTarget in (self.failedGetJsonConfigFileBaseName.set_target_from_file, self.failedGetJsonConfigFileBaseName.set_target_from_instance):
            self.failedGetJsonConfigFileBaseName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonConfigFileBaseName.targetConfigIsValid == True
            assert self.failedGetJsonConfigFileBaseName.targetConfigFormat == "json"
            assert self.failedGetJsonConfigFileBaseName.targetConfigIsComplete == True

            checksum = self.failedGetJsonConfigFileBaseName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonConfigFileBaseName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetJsonConfigFileBaseName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetJsonConfigFileBaseName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetJsonConfigFileBaseName, attrName, newValue)
            assert getattr(self.failedGetJsonConfigFileBaseName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonConfigFileBaseName, attrName, badValue)

            assert getattr(self.failedGetJsonConfigFileBaseName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetJsonConfigFileBaseName, attrName)
            assert getattr(self.failedGetJsonConfigFileBaseName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonConfigFileBaseName, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonConfigFileBaseName, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonConfigFileBaseName.check_attributes_conformity() == False
            assert self.failedGetJsonConfigFileBaseName.to_dict() == {}
            assert str(self.failedGetJsonConfigFileBaseName) == "class not conform"

            setattr(self.failedGetJsonConfigFileBaseName, f"_{attrName}", goodValue)
            assert self.failedGetJsonConfigFileBaseName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetJsonConfigFileBaseName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetJsonConfigFileBaseName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetJsonConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonConfigFileBaseName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetJsonConfigFileBaseName.to_dict()
        checksum = self.failedGetJsonConfigFileBaseName.checksum

        assert self.failedGetJsonConfigFileBaseName.update("not_a_dict") == False
        assert self.failedGetJsonConfigFileBaseName.update({"unknownKey": 1}) == False
        assert self.failedGetJsonConfigFileBaseName.from_dict("not_a_dict") == False
        assert self.failedGetJsonConfigFileBaseName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileBaseName.checksum == checksum

        with mock.patch.object(FailedGetJsonFileBaseName, "to_dict", return_value=False):
            assert self.failedGetJsonConfigFileBaseName.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileBaseName, "from_dict", return_value=False):
            assert self.failedGetJsonConfigFileBaseName.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileBaseName, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonConfigFileBaseName.check_attributes_conformity() == False

        self.failedGetJsonConfigFileBaseName.lock()
        assert self.failedGetJsonConfigFileBaseName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetJsonConfigFileBaseName.from_dict(data) == False