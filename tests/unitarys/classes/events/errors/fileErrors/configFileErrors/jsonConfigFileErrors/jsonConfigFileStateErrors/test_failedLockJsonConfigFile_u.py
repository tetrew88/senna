"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedLockJsonConfigFile import *

class Test_failedLockJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedLockJsonConfigFile

            attribute:
                failedLockJsonConfigFile: class to test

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
        self.failedLockJsonConfigFile = FailedLockJsonConfigFile(
            id=1,
            stateName="readOnly",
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
            event="failed lock json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLockFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLockJsonConfigFile, FailedLockJsonConfigFile)
        assert isinstance(self.failedLockJsonConfigFile, FileStateError)
        assert isinstance(self.failedLockJsonConfigFile, ClassStateError)
        assert isinstance(self.failedLockJsonConfigFile, ClassStateEvent)
        assert isinstance(self.failedLockJsonConfigFile, ClassError)
        assert isinstance(self.failedLockJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedLockJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedLockJsonConfigFile, ClassEvent)
        assert isinstance(self.failedLockJsonConfigFile, Error)
        assert isinstance(self.failedLockJsonConfigFile, Event)
        assert isinstance(self.failedLockJsonConfigFile, MainClass)
        assert isinstance(self.failedLockJsonConfigFile, Exception)

        assert self.failedLockJsonConfigFile.id == 1
        assert self.failedLockJsonConfigFile.stateName == "readOnly"
        assert self.failedLockJsonConfigFile.oldState == "False"
        assert self.failedLockJsonConfigFile.newState == "True"
        assert self.failedLockJsonConfigFile.targetId == 42
        assert self.failedLockJsonConfigFile.eventType == "jsonConfigFileStateError"
        assert self.failedLockJsonConfigFile.event == "failed lock json config file"
        assert self.failedLockJsonConfigFile.eventCode == 500
        assert self.failedLockJsonConfigFile.classType == "FailedLockJsonConfigFile"
        assert self.failedLockJsonConfigFile.className == "FailedLockJsonConfigFile"
        assert self.failedLockJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStateError"
        assert defaultErr.event == "failed lock json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockJsonConfigFile):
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
            FailedLockJsonConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockJsonConfigFile.to_dict()
        createdError = FailedLockJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockJsonConfigFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockJsonConfigFile.to_json()
        createdError = FailedLockJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockJsonConfigFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockJsonConfigFile.to_bytes()
        createdError = FailedLockJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockJsonConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockJsonConfigFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLockJsonConfigFile.set_target_from_file, self.failedLockJsonConfigFile.set_target_from_instance):
            self.failedLockJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLockJsonConfigFile.targetId == 55
            assert self.failedLockJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedLockJsonConfigFile.targetClassId == 12
            assert self.failedLockJsonConfigFile.targetClassCode == 0x120
            assert self.failedLockJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedLockJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedLockJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLockJsonConfigFile.targetId == 55
            assert self.failedLockJsonConfigFile.targetFileSize == sourceFile.fileSize

        self.failedLockJsonConfigFile.lock()
        assert self.failedLockJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedLockJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLockJsonConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLockJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLockJsonConfigFile.update({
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
        assert self.failedLockJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedLockJsonConfigFile.targetFileName == "updated.json"
        assert self.failedLockJsonConfigFile.targetFileSize == 88
        assert self.failedLockJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLockJsonConfigFile.targetId == 43
        assert self.failedLockJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLockJsonConfigFile(
            stateName="readOnly_identity",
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
            event="failed lock file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLockFile_identity",
            description="instance of failed lock json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed lock json config file error_identity",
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
                FailedLockJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedLockJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedLockJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLockJsonConfigFile, FileEvent)
        assert isinstance(self.failedLockJsonConfigFile, FileError)
        assert isinstance(self.failedLockJsonConfigFile, FileStateError)
        assert isinstance(self.failedLockJsonConfigFile, FailedLockFile)
        assert isinstance(self.failedLockJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedLockJsonConfigFile, JsonFileError)
        assert isinstance(self.failedLockJsonConfigFile, JsonFileStateError)
        assert isinstance(self.failedLockJsonConfigFile, FailedLockJsonFile)
        assert isinstance(self.failedLockJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedLockJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedLockJsonConfigFile, ConfigFileStateError)
        assert isinstance(self.failedLockJsonConfigFile, FailedLockConfigFile)
        assert isinstance(self.failedLockJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedLockJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedLockJsonConfigFile, JsonConfigFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedLockJsonConfigFile.set_target_from_file, self.failedLockJsonConfigFile.set_target_from_instance):
            self.failedLockJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedLockJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockJsonConfigFile.targetJsonIsValid == True
            assert self.failedLockJsonConfigFile.targetJsonRootType == "object"
            assert self.failedLockJsonConfigFile.targetJsonLength == 2

            checksum = self.failedLockJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedLockJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedLockJsonConfigFile, attrName, newValue)
            assert getattr(self.failedLockJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockJsonConfigFile, attrName, badValue)

            assert getattr(self.failedLockJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedLockJsonConfigFile, attrName)
            assert getattr(self.failedLockJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockJsonConfigFile.check_attributes_conformity() == False
            assert self.failedLockJsonConfigFile.to_dict() == {}
            assert str(self.failedLockJsonConfigFile) == "class not conform"

            setattr(self.failedLockJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedLockJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedLockJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedLockJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedLockJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockJsonConfigFile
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

        for setTarget in (self.failedLockJsonConfigFile.set_target_from_file, self.failedLockJsonConfigFile.set_target_from_instance):
            self.failedLockJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedLockJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockJsonConfigFile.targetConfigIsValid == True
            assert self.failedLockJsonConfigFile.targetConfigFormat == "json"
            assert self.failedLockJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedLockJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedLockJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedLockJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedLockJsonConfigFile, attrName, newValue)
            assert getattr(self.failedLockJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockJsonConfigFile, attrName, badValue)

            assert getattr(self.failedLockJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLockJsonConfigFile, attrName)
            assert getattr(self.failedLockJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockJsonConfigFile.check_attributes_conformity() == False
            assert self.failedLockJsonConfigFile.to_dict() == {}
            assert str(self.failedLockJsonConfigFile) == "class not conform"

            setattr(self.failedLockJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedLockJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedLockJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedLockJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedLockJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedLockJsonConfigFile.to_dict()
        checksum = self.failedLockJsonConfigFile.checksum

        assert self.failedLockJsonConfigFile.update("not_a_dict") == False
        assert self.failedLockJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedLockJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedLockJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedLockJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedLockJsonFile, "to_dict", return_value=False):
            assert self.failedLockJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedLockJsonFile, "from_dict", return_value=False):
            assert self.failedLockJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedLockJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedLockJsonConfigFile.check_attributes_conformity() == False

        self.failedLockJsonConfigFile.lock()
        assert self.failedLockJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedLockJsonConfigFile.from_dict(data) == False