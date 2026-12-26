"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.failedInspectJsonConfigFile import *

class Test_failedInspectJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedInspectJsonConfigFile

            attribute:
                failedInspectJsonConfigFile: class to test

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
        self.failedInspectJsonConfigFile = FailedInspectJsonConfigFile(
            id=1,
            accessorName="testInspector",
            accessType="inspect",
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
            event="failed inspect json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInspectJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInspectJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInspectJsonConfigFile, FailedInspectJsonConfigFile)
        assert isinstance(self.failedInspectJsonConfigFile, FileAccessError)
        assert isinstance(self.failedInspectJsonConfigFile, ClassAccessError)
        assert isinstance(self.failedInspectJsonConfigFile, ClassAccessEvent)
        assert isinstance(self.failedInspectJsonConfigFile, ClassError)
        assert isinstance(self.failedInspectJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedInspectJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedInspectJsonConfigFile, ClassEvent)
        assert isinstance(self.failedInspectJsonConfigFile, Error)
        assert isinstance(self.failedInspectJsonConfigFile, Event)
        assert isinstance(self.failedInspectJsonConfigFile, MainClass)
        assert isinstance(self.failedInspectJsonConfigFile, Exception)

        assert self.failedInspectJsonConfigFile.id == 1
        assert self.failedInspectJsonConfigFile.accessorName == "testInspector"
        assert self.failedInspectJsonConfigFile.accessType == "inspect"
        assert self.failedInspectJsonConfigFile.targetId == 42
        assert self.failedInspectJsonConfigFile.eventType == "jsonConfigFileAccessError"
        assert self.failedInspectJsonConfigFile.event == "failed inspect json config file"
        assert self.failedInspectJsonConfigFile.eventCode == 500
        assert self.failedInspectJsonConfigFile.classType == "FailedInspectJsonConfigFile"
        assert self.failedInspectJsonConfigFile.className == "FailedInspectJsonConfigFile"
        assert self.failedInspectJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInspectJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "inspect"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileAccessError"
        assert defaultErr.event == "failed inspect json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInspectJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInspectJsonConfigFile):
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
            FailedInspectJsonConfigFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInspectJsonConfigFile.to_dict()
        createdError = FailedInspectJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInspectJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectJsonConfigFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInspectJsonConfigFile.to_json()
        createdError = FailedInspectJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInspectJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectJsonConfigFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInspectJsonConfigFile.to_bytes()
        createdError = FailedInspectJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInspectJsonConfigFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectJsonConfigFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedInspectJsonConfigFile.set_target_from_file, self.failedInspectJsonConfigFile.set_target_from_instance):
            self.failedInspectJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedInspectJsonConfigFile.targetId == 55
            assert self.failedInspectJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedInspectJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedInspectJsonConfigFile.targetClassId == 12
            assert self.failedInspectJsonConfigFile.targetClassCode == 0x120
            assert self.failedInspectJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedInspectJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedInspectJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedInspectJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedInspectJsonConfigFile.targetId == 55
            assert self.failedInspectJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedInspectJsonConfigFile.lock()
        assert self.failedInspectJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedInspectJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedInspectJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedInspectJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedInspectJsonConfigFile.update({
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
        assert self.failedInspectJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedInspectJsonConfigFile.targetFileName == "updated.json"
        assert self.failedInspectJsonConfigFile.targetFileSize == 88
        assert self.failedInspectJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedInspectJsonConfigFile.targetId == 43
        assert self.failedInspectJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedInspectJsonConfigFile(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="failed inspect file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFile_identity",
            description="instance of failed inspect json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed inspect json config file error_identity",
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
                FailedInspectJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedInspectJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedInspectJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedInspectJsonConfigFile, FileEvent)
        assert isinstance(self.failedInspectJsonConfigFile, FileError)
        assert isinstance(self.failedInspectJsonConfigFile, FileAccessError)
        assert isinstance(self.failedInspectJsonConfigFile, FailedInspectFile)
        assert isinstance(self.failedInspectJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedInspectJsonConfigFile, JsonFileError)
        assert isinstance(self.failedInspectJsonConfigFile, JsonFileAccessError)
        assert isinstance(self.failedInspectJsonConfigFile, FailedInspectJsonFile)
        assert isinstance(self.failedInspectJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedInspectJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedInspectJsonConfigFile, ConfigFileAccessError)
        assert isinstance(self.failedInspectJsonConfigFile, FailedInspectConfigFile)
        assert isinstance(self.failedInspectJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedInspectJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedInspectJsonConfigFile, JsonConfigFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedInspectJsonConfigFile.set_target_from_file, self.failedInspectJsonConfigFile.set_target_from_instance):
            self.failedInspectJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedInspectJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedInspectJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedInspectJsonConfigFile.targetJsonIsValid == True
            assert self.failedInspectJsonConfigFile.targetJsonRootType == "object"
            assert self.failedInspectJsonConfigFile.targetJsonLength == 2

            checksum = self.failedInspectJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedInspectJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedInspectJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedInspectJsonConfigFile, attrName, newValue)
            assert getattr(self.failedInspectJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectJsonConfigFile, attrName, badValue)

            assert getattr(self.failedInspectJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedInspectJsonConfigFile, attrName)
            assert getattr(self.failedInspectJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedInspectJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedInspectJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedInspectJsonConfigFile.check_attributes_conformity() == False
            assert self.failedInspectJsonConfigFile.to_dict() == {}
            assert str(self.failedInspectJsonConfigFile) == "class not conform"

            setattr(self.failedInspectJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedInspectJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedInspectJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedInspectJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedInspectJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedInspectJsonConfigFile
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

        for setTarget in (self.failedInspectJsonConfigFile.set_target_from_file, self.failedInspectJsonConfigFile.set_target_from_instance):
            self.failedInspectJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedInspectJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedInspectJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedInspectJsonConfigFile.targetConfigIsValid == True
            assert self.failedInspectJsonConfigFile.targetConfigFormat == "json"
            assert self.failedInspectJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedInspectJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedInspectJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedInspectJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedInspectJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedInspectJsonConfigFile, attrName, newValue)
            assert getattr(self.failedInspectJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectJsonConfigFile, attrName, badValue)

            assert getattr(self.failedInspectJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedInspectJsonConfigFile, attrName)
            assert getattr(self.failedInspectJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedInspectJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedInspectJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedInspectJsonConfigFile.check_attributes_conformity() == False
            assert self.failedInspectJsonConfigFile.to_dict() == {}
            assert str(self.failedInspectJsonConfigFile) == "class not conform"

            setattr(self.failedInspectJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedInspectJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedInspectJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedInspectJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedInspectJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedInspectJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedInspectJsonConfigFile.to_dict()
        checksum = self.failedInspectJsonConfigFile.checksum

        assert self.failedInspectJsonConfigFile.update("not_a_dict") == False
        assert self.failedInspectJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedInspectJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedInspectJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedInspectJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedInspectJsonFile, "to_dict", return_value=False):
            assert self.failedInspectJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedInspectJsonFile, "from_dict", return_value=False):
            assert self.failedInspectJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedInspectJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedInspectJsonConfigFile.check_attributes_conformity() == False

        self.failedInspectJsonConfigFile.lock()
        assert self.failedInspectJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedInspectJsonConfigFile.from_dict(data) == False