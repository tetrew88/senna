"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileExtraData import *

class Test_failedUpdateConfigFileExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileExtraData

            attribute:
                failedUpdateConfigFileExtraData: class to test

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
        self.failedUpdateConfigFileExtraData = FailedUpdateConfigFileExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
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
            eventType="configFileMetadataError",
            event="failed update config file extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateConfigFileExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateConfigFileExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateConfigFileExtraData, FailedUpdateConfigFileExtraData)
        assert isinstance(self.failedUpdateConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateConfigFileExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateConfigFileExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateConfigFileExtraData, ClassError)
        assert isinstance(self.failedUpdateConfigFileExtraData, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileExtraData, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileExtraData, ClassEvent)
        assert isinstance(self.failedUpdateConfigFileExtraData, Error)
        assert isinstance(self.failedUpdateConfigFileExtraData, Event)
        assert isinstance(self.failedUpdateConfigFileExtraData, MainClass)
        assert isinstance(self.failedUpdateConfigFileExtraData, Exception)

        assert self.failedUpdateConfigFileExtraData.id == 1
        assert self.failedUpdateConfigFileExtraData.metadataField == "extraData"
        assert self.failedUpdateConfigFileExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateConfigFileExtraData.targetId == 42
        assert self.failedUpdateConfigFileExtraData.eventType == "configFileMetadataError"
        assert self.failedUpdateConfigFileExtraData.event == "failed update config file extra data"
        assert self.failedUpdateConfigFileExtraData.eventCode == 500
        assert self.failedUpdateConfigFileExtraData.classType == "FailedUpdateConfigFileExtraData"
        assert self.failedUpdateConfigFileExtraData.className == "FailedUpdateConfigFileExtraData"
        assert self.failedUpdateConfigFileExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateConfigFileExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileMetadataError"
        assert defaultErr.event == "failed update config file extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateConfigFileExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateConfigFileExtraData):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateConfigFileExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateConfigFileExtraData.to_dict()
        createdError = FailedUpdateConfigFileExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateConfigFileExtraData.to_json()
        createdError = FailedUpdateConfigFileExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateConfigFileExtraData.to_bytes()
        createdError = FailedUpdateConfigFileExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateConfigFileExtraData.set_target_from_file, self.failedUpdateConfigFileExtraData.set_target_from_instance):
            self.failedUpdateConfigFileExtraData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileExtraData.targetId == 55
            assert self.failedUpdateConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileExtraData.targetClassName == "CustomFile"
            assert self.failedUpdateConfigFileExtraData.targetClassId == 12
            assert self.failedUpdateConfigFileExtraData.targetClassCode == 0x120
            assert self.failedUpdateConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileExtraData.targetFileName == sourceFile.fileName
            assert self.failedUpdateConfigFileExtraData.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateConfigFileExtraData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateConfigFileExtraData.targetId == 55
            assert self.failedUpdateConfigFileExtraData.targetFileSize == sourceFile.fileSize

        self.failedUpdateConfigFileExtraData.lock()
        assert self.failedUpdateConfigFileExtraData.set_target_from_file(sourceFile) == False
        assert self.failedUpdateConfigFileExtraData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateConfigFileExtraData.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateConfigFileExtraData.update({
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
        assert self.failedUpdateConfigFileExtraData.targetFilePath == "data/updated.toml"
        assert self.failedUpdateConfigFileExtraData.targetFileName == "updated.toml"
        assert self.failedUpdateConfigFileExtraData.targetFileSize == 88
        assert self.failedUpdateConfigFileExtraData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateConfigFileExtraData.targetId == 43
        assert self.failedUpdateConfigFileExtraData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFileExtraData(
            metadataField="extraData_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update config file extra data_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileExtraData_identity",
            description="instance of failed update config file extra data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileExtraData_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file extra data error_identity",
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
                FailedUpdateConfigFileExtraData.__init_from_dict__(instance.to_dict()),
                FailedUpdateConfigFileExtraData.__init_from_json__(instance.to_json()),
                FailedUpdateConfigFileExtraData.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateConfigFileExtraData, FileEvent)
        assert isinstance(self.failedUpdateConfigFileExtraData, FileError)
        assert isinstance(self.failedUpdateConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateConfigFileExtraData, FailedUpdateFileExtraData)
        assert isinstance(self.failedUpdateConfigFileExtraData, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileExtraData, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileExtraData, ConfigFileMetadataError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateConfigFileExtraData.set_target_from_file, self.failedUpdateConfigFileExtraData.set_target_from_instance):
            self.failedUpdateConfigFileExtraData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileExtraData.targetConfigIsValid == True
            assert self.failedUpdateConfigFileExtraData.targetConfigFormat == "toml"
            assert self.failedUpdateConfigFileExtraData.targetConfigIsComplete == True

            checksum = self.failedUpdateConfigFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateConfigFileExtraData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateConfigFileExtraData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileExtraData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateConfigFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateConfigFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateConfigFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateConfigFileExtraData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateConfigFileExtraData, attrName)
            assert getattr(self.failedUpdateConfigFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateConfigFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateConfigFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateConfigFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateConfigFileExtraData.to_dict() == {}
            assert str(self.failedUpdateConfigFileExtraData) == "class not conform"

            setattr(self.failedUpdateConfigFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateConfigFileExtraData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateConfigFileExtraData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateConfigFileExtraData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateConfigFileExtraData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateConfigFileExtraData.to_dict()
        checksum = self.failedUpdateConfigFileExtraData.checksum

        assert self.failedUpdateConfigFileExtraData.update("not_a_dict") == False
        assert self.failedUpdateConfigFileExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFileExtraData.from_dict("not_a_dict") == False
        assert self.failedUpdateConfigFileExtraData.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileExtraData.checksum == checksum

        with mock.patch.object(FailedUpdateFileExtraData, "to_dict", return_value=False):
            assert self.failedUpdateConfigFileExtraData.to_dict() == {}
        with mock.patch.object(FailedUpdateFileExtraData, "from_dict", return_value=False):
            assert self.failedUpdateConfigFileExtraData.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileExtraData, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateConfigFileExtraData.check_attributes_conformity() == False

        self.failedUpdateConfigFileExtraData.lock()
        assert self.failedUpdateConfigFileExtraData.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileExtraData.from_dict(data) == False