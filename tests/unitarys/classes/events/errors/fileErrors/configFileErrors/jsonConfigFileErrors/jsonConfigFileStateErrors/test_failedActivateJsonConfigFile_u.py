"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedActivateJsonConfigFile import *

class Test_failedActivateJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedActivateJsonConfigFile

            attribute:
                failedActivateJsonConfigFile: class to test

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
        self.failedActivateJsonConfigFile = FailedActivateJsonConfigFile(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="jsonConfigFileStateError",
            event="failed activate json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateJsonConfigFile, FailedActivateJsonConfigFile)
        assert isinstance(self.failedActivateJsonConfigFile, FileStateError)
        assert isinstance(self.failedActivateJsonConfigFile, ClassStateError)
        assert isinstance(self.failedActivateJsonConfigFile, ClassStateEvent)
        assert isinstance(self.failedActivateJsonConfigFile, ClassError)
        assert isinstance(self.failedActivateJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedActivateJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedActivateJsonConfigFile, ClassEvent)
        assert isinstance(self.failedActivateJsonConfigFile, Error)
        assert isinstance(self.failedActivateJsonConfigFile, Event)
        assert isinstance(self.failedActivateJsonConfigFile, MainClass)
        assert isinstance(self.failedActivateJsonConfigFile, Exception)

        assert self.failedActivateJsonConfigFile.id == 1
        assert self.failedActivateJsonConfigFile.stateName == "isActive"
        assert self.failedActivateJsonConfigFile.oldState == "False"
        assert self.failedActivateJsonConfigFile.newState == "True"
        assert self.failedActivateJsonConfigFile.targetId == 42
        assert self.failedActivateJsonConfigFile.eventType == "jsonConfigFileStateError"
        assert self.failedActivateJsonConfigFile.event == "failed activate json config file"
        assert self.failedActivateJsonConfigFile.eventCode == 500
        assert self.failedActivateJsonConfigFile.classType == "FailedActivateJsonConfigFile"
        assert self.failedActivateJsonConfigFile.className == "FailedActivateJsonConfigFile"
        assert self.failedActivateJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStateError"
        assert defaultErr.event == "failed activate json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedActivateJsonConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateJsonConfigFile.to_dict()
        createdError = FailedActivateJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonConfigFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateJsonConfigFile.to_json()
        createdError = FailedActivateJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonConfigFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateJsonConfigFile.to_bytes()
        createdError = FailedActivateJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonConfigFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedActivateJsonConfigFile.set_target_from_file, self.failedActivateJsonConfigFile.set_target_from_instance):
            self.failedActivateJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedActivateJsonConfigFile.targetId == 55
            assert self.failedActivateJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedActivateJsonConfigFile.targetClassId == 12
            assert self.failedActivateJsonConfigFile.targetClassCode == 0x120
            assert self.failedActivateJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedActivateJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedActivateJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedActivateJsonConfigFile.targetId == 55
            assert self.failedActivateJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedActivateJsonConfigFile.lock()
        assert self.failedActivateJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedActivateJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedActivateJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedActivateJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedActivateJsonConfigFile.update({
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
        assert self.failedActivateJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedActivateJsonConfigFile.targetFileName == "updated.json"
        assert self.failedActivateJsonConfigFile.targetFileSize == 88
        assert self.failedActivateJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedActivateJsonConfigFile.targetId == 43
        assert self.failedActivateJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateJsonConfigFile(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed activate file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateFile_identity",
            description="instance of failed activate json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate json config file error_identity",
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
                FailedActivateJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedActivateJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedActivateJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedActivateJsonConfigFile, FileEvent)
        assert isinstance(self.failedActivateJsonConfigFile, FileError)
        assert isinstance(self.failedActivateJsonConfigFile, FileStateError)
        assert isinstance(self.failedActivateJsonConfigFile, FailedActivateFile)
        assert isinstance(self.failedActivateJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedActivateJsonConfigFile, JsonFileError)
        assert isinstance(self.failedActivateJsonConfigFile, JsonFileStateError)
        assert isinstance(self.failedActivateJsonConfigFile, FailedActivateJsonFile)
        assert isinstance(self.failedActivateJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedActivateJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedActivateJsonConfigFile, ConfigFileStateError)
        assert isinstance(self.failedActivateJsonConfigFile, FailedActivateConfigFile)
        assert isinstance(self.failedActivateJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedActivateJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedActivateJsonConfigFile, JsonConfigFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedActivateJsonConfigFile.set_target_from_file, self.failedActivateJsonConfigFile.set_target_from_instance):
            self.failedActivateJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedActivateJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateJsonConfigFile.targetJsonIsValid == True
            assert self.failedActivateJsonConfigFile.targetJsonRootType == "object"
            assert self.failedActivateJsonConfigFile.targetJsonLength == 2

            checksum = self.failedActivateJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedActivateJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedActivateJsonConfigFile, attrName, newValue)
            assert getattr(self.failedActivateJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateJsonConfigFile, attrName, badValue)

            assert getattr(self.failedActivateJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedActivateJsonConfigFile, attrName)
            assert getattr(self.failedActivateJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateJsonConfigFile.check_attributes_conformity() == False
            assert self.failedActivateJsonConfigFile.to_dict() == {}
            assert str(self.failedActivateJsonConfigFile) == "class not conform"

            setattr(self.failedActivateJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedActivateJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedActivateJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedActivateJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedActivateJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateJsonConfigFile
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

        for setTarget in (self.failedActivateJsonConfigFile.set_target_from_file, self.failedActivateJsonConfigFile.set_target_from_instance):
            self.failedActivateJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedActivateJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateJsonConfigFile.targetConfigIsValid == True
            assert self.failedActivateJsonConfigFile.targetConfigFormat == "json"
            assert self.failedActivateJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedActivateJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedActivateJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedActivateJsonConfigFile, attrName, newValue)
            assert getattr(self.failedActivateJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateJsonConfigFile, attrName, badValue)

            assert getattr(self.failedActivateJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedActivateJsonConfigFile, attrName)
            assert getattr(self.failedActivateJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateJsonConfigFile.check_attributes_conformity() == False
            assert self.failedActivateJsonConfigFile.to_dict() == {}
            assert str(self.failedActivateJsonConfigFile) == "class not conform"

            setattr(self.failedActivateJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedActivateJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedActivateJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedActivateJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedActivateJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedActivateJsonConfigFile.to_dict()
        checksum = self.failedActivateJsonConfigFile.checksum

        assert self.failedActivateJsonConfigFile.update("not_a_dict") == False
        assert self.failedActivateJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedActivateJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedActivateJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedActivateJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedActivateJsonFile, "to_dict", return_value=False):
            assert self.failedActivateJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedActivateJsonFile, "from_dict", return_value=False):
            assert self.failedActivateJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedActivateJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedActivateJsonConfigFile.check_attributes_conformity() == False

        self.failedActivateJsonConfigFile.lock()
        assert self.failedActivateJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedActivateJsonConfigFile.from_dict(data) == False