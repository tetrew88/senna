"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedActivateConfigFile import *

class Test_failedActivateConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedActivateConfigFile

            attribute:
                failedActivateConfigFile: class to test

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
        self.failedActivateConfigFile = FailedActivateConfigFile(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileStateError",
            event="failed activate config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateConfigFile",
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
        assert isinstance(self.failedActivateConfigFile, FailedActivateConfigFile)
        assert isinstance(self.failedActivateConfigFile, FileStateError)
        assert isinstance(self.failedActivateConfigFile, ClassStateError)
        assert isinstance(self.failedActivateConfigFile, ClassStateEvent)
        assert isinstance(self.failedActivateConfigFile, ClassError)
        assert isinstance(self.failedActivateConfigFile, ConfigFileError)
        assert isinstance(self.failedActivateConfigFile, ConfigFileEvent)
        assert isinstance(self.failedActivateConfigFile, ClassEvent)
        assert isinstance(self.failedActivateConfigFile, Error)
        assert isinstance(self.failedActivateConfigFile, Event)
        assert isinstance(self.failedActivateConfigFile, MainClass)
        assert isinstance(self.failedActivateConfigFile, Exception)

        assert self.failedActivateConfigFile.id == 1
        assert self.failedActivateConfigFile.stateName == "isActive"
        assert self.failedActivateConfigFile.oldState == "False"
        assert self.failedActivateConfigFile.newState == "True"
        assert self.failedActivateConfigFile.targetId == 42
        assert self.failedActivateConfigFile.eventType == "configFileStateError"
        assert self.failedActivateConfigFile.event == "failed activate config file"
        assert self.failedActivateConfigFile.eventCode == 500
        assert self.failedActivateConfigFile.classType == "FailedActivateConfigFile"
        assert self.failedActivateConfigFile.className == "FailedActivateConfigFile"
        assert self.failedActivateConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "failed activate config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateConfigFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedActivateConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateConfigFile.to_dict()
        createdError = FailedActivateConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateConfigFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateConfigFile.to_json()
        createdError = FailedActivateConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateConfigFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateConfigFile.to_bytes()
        createdError = FailedActivateConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateConfigFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedActivateConfigFile.set_target_from_file, self.failedActivateConfigFile.set_target_from_instance):
            self.failedActivateConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedActivateConfigFile.targetId == 55
            assert self.failedActivateConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateConfigFile.targetClassName == "CustomFile"
            assert self.failedActivateConfigFile.targetClassId == 12
            assert self.failedActivateConfigFile.targetClassCode == 0x120
            assert self.failedActivateConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateConfigFile.targetFileName == sourceFile.fileName
            assert self.failedActivateConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedActivateConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedActivateConfigFile.targetId == 55
            assert self.failedActivateConfigFile.targetFileSize == sourceFile.fileSize

        self.failedActivateConfigFile.lock()
        assert self.failedActivateConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedActivateConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedActivateConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedActivateConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedActivateConfigFile.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedActivateConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedActivateConfigFile.targetFileName == "updated.toml"
        assert self.failedActivateConfigFile.targetFileSize == 88
        assert self.failedActivateConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedActivateConfigFile.targetId == 43
        assert self.failedActivateConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateConfigFile(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            description="instance of failed activate config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate config file error_identity",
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
                FailedActivateConfigFile.__init_from_dict__(instance.to_dict()),
                FailedActivateConfigFile.__init_from_json__(instance.to_json()),
                FailedActivateConfigFile.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedActivateConfigFile, FileEvent)
        assert isinstance(self.failedActivateConfigFile, FileError)
        assert isinstance(self.failedActivateConfigFile, FileStateError)
        assert isinstance(self.failedActivateConfigFile, FailedActivateFile)
        assert isinstance(self.failedActivateConfigFile, ConfigFileEvent)
        assert isinstance(self.failedActivateConfigFile, ConfigFileError)
        assert isinstance(self.failedActivateConfigFile, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedActivateConfigFile.set_target_from_file, self.failedActivateConfigFile.set_target_from_instance):
            self.failedActivateConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedActivateConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateConfigFile.targetConfigIsValid == True
            assert self.failedActivateConfigFile.targetConfigFormat == "toml"
            assert self.failedActivateConfigFile.targetConfigIsComplete == True

            checksum = self.failedActivateConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedActivateConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedActivateConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedActivateConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedActivateConfigFile, attrName, newValue)
            assert getattr(self.failedActivateConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateConfigFile, attrName, badValue)

            assert getattr(self.failedActivateConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedActivateConfigFile, attrName)
            assert getattr(self.failedActivateConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateConfigFile.check_attributes_conformity() == False
            assert self.failedActivateConfigFile.to_dict() == {}
            assert str(self.failedActivateConfigFile) == "class not conform"

            setattr(self.failedActivateConfigFile, f"_{attrName}", goodValue)
            assert self.failedActivateConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedActivateConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedActivateConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedActivateConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedActivateConfigFile.to_dict()
        checksum = self.failedActivateConfigFile.checksum

        assert self.failedActivateConfigFile.update("not_a_dict") == False
        assert self.failedActivateConfigFile.update({"unknownKey": 1}) == False
        assert self.failedActivateConfigFile.from_dict("not_a_dict") == False
        assert self.failedActivateConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedActivateConfigFile.checksum == checksum

        with mock.patch.object(FailedActivateFile, "to_dict", return_value=False):
            assert self.failedActivateConfigFile.to_dict() == {}
        with mock.patch.object(FailedActivateFile, "from_dict", return_value=False):
            assert self.failedActivateConfigFile.from_dict(data) == False
        with mock.patch.object(FailedActivateFile, "check_attributes_conformity", return_value=False):
            assert self.failedActivateConfigFile.check_attributes_conformity() == False

        self.failedActivateConfigFile.lock()
        assert self.failedActivateConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedActivateConfigFile.from_dict(data) == False