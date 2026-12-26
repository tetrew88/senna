"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileSourceName import *

class Test_failedUpdateJsonConfigFileSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileSourceName

            attribute:
                failedUpdateJsonConfigFileSourceName: class to test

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
        self.failedUpdateJsonConfigFileSourceName = FailedUpdateJsonConfigFileSourceName(
            id=1,
            metadataField="sourceName",
            modifiedKeys=["sourceName"],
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
            eventType="jsonConfigFileMetadataError",
            event="failed update json config file source name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonConfigFileSourceName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonConfigFileSourceName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileSourceNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FailedUpdateJsonConfigFileSourceName)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ClassError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ClassEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, Error)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, Event)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, MainClass)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, Exception)

        assert self.failedUpdateJsonConfigFileSourceName.id == 1
        assert self.failedUpdateJsonConfigFileSourceName.metadataField == "sourceName"
        assert self.failedUpdateJsonConfigFileSourceName.modifiedKeys == ["sourceName"]
        assert self.failedUpdateJsonConfigFileSourceName.targetId == 42
        assert self.failedUpdateJsonConfigFileSourceName.eventType == "jsonConfigFileMetadataError"
        assert self.failedUpdateJsonConfigFileSourceName.event == "failed update json config file source name"
        assert self.failedUpdateJsonConfigFileSourceName.eventCode == 500
        assert self.failedUpdateJsonConfigFileSourceName.classType == "FailedUpdateJsonConfigFileSourceName"
        assert self.failedUpdateJsonConfigFileSourceName.className == "FailedUpdateJsonConfigFileSourceName"
        assert self.failedUpdateJsonConfigFileSourceName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonConfigFileSourceName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "sourceName"
        assert defaultErr.modifiedKeys == ["sourceName"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileMetadataError"
        assert defaultErr.event == "failed update json config file source name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonConfigFileSourceName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonConfigFileSourceName):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateJsonConfigFileSourceName(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonConfigFileSourceName.to_dict()
        createdError = FailedUpdateJsonConfigFileSourceName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonConfigFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "sourceName"
        assert createdError.modifiedKeys == ["sourceName"]
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileSourceName.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonConfigFileSourceName.to_json()
        createdError = FailedUpdateJsonConfigFileSourceName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonConfigFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileSourceName.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonConfigFileSourceName.to_bytes()
        createdError = FailedUpdateJsonConfigFileSourceName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonConfigFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileSourceName.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonConfigFileSourceName.set_target_from_file, self.failedUpdateJsonConfigFileSourceName.set_target_from_instance):
            self.failedUpdateJsonConfigFileSourceName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileSourceName.targetId == 55
            assert self.failedUpdateJsonConfigFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileSourceName.targetClassName == "CustomFile"
            assert self.failedUpdateJsonConfigFileSourceName.targetClassId == 12
            assert self.failedUpdateJsonConfigFileSourceName.targetClassCode == 0x120
            assert self.failedUpdateJsonConfigFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileSourceName.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonConfigFileSourceName.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonConfigFileSourceName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonConfigFileSourceName.targetId == 55
            assert self.failedUpdateJsonConfigFileSourceName.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonConfigFileSourceName.lock()
        assert self.failedUpdateJsonConfigFileSourceName.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonConfigFileSourceName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonConfigFileSourceName.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonConfigFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonConfigFileSourceName.update({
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
        assert self.failedUpdateJsonConfigFileSourceName.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonConfigFileSourceName.targetFileName == "updated.json"
        assert self.failedUpdateJsonConfigFileSourceName.targetFileSize == 88
        assert self.failedUpdateJsonConfigFileSourceName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonConfigFileSourceName.targetId == 43
        assert self.failedUpdateJsonConfigFileSourceName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonConfigFileSourceName(
            metadataField="sourceName_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update json config file source name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileSourceName_identity",
            description="instance of failed update json config file source name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileSourceName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json config file source name error_identity",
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
                FailedUpdateJsonConfigFileSourceName.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonConfigFileSourceName.__init_from_json__(instance.to_json()),
                FailedUpdateJsonConfigFileSourceName.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FileError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FailedUpdateFileSourceName)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonFileError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FailedUpdateJsonFileSourceName)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, FailedUpdateConfigFileSourceName)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileSourceName, JsonConfigFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFileSourceName.set_target_from_file, self.failedUpdateJsonConfigFileSourceName.set_target_from_instance):
            self.failedUpdateJsonConfigFileSourceName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileSourceName.targetJsonIsValid == True
            assert self.failedUpdateJsonConfigFileSourceName.targetJsonRootType == "object"
            assert self.failedUpdateJsonConfigFileSourceName.targetJsonLength == 2

            checksum = self.failedUpdateJsonConfigFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileSourceName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileSourceName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonConfigFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileSourceName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileSourceName, attrName)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileSourceName.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileSourceName) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileSourceName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileSourceName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonConfigFileSourceName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonConfigFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileSourceName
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

        for setTarget in (self.failedUpdateJsonConfigFileSourceName.set_target_from_file, self.failedUpdateJsonConfigFileSourceName.set_target_from_instance):
            self.failedUpdateJsonConfigFileSourceName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileSourceName.targetConfigIsValid == True
            assert self.failedUpdateJsonConfigFileSourceName.targetConfigFormat == "json"
            assert self.failedUpdateJsonConfigFileSourceName.targetConfigIsComplete == True

            checksum = self.failedUpdateJsonConfigFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileSourceName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileSourceName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileSourceName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateJsonConfigFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileSourceName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileSourceName, attrName)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileSourceName.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileSourceName) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileSourceName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileSourceName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateJsonConfigFileSourceName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateJsonConfigFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileSourceName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateJsonConfigFileSourceName.to_dict()
        checksum = self.failedUpdateJsonConfigFileSourceName.checksum

        assert self.failedUpdateJsonConfigFileSourceName.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFileSourceName.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileSourceName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileSourceName.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileSourceName, "to_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileSourceName.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileSourceName, "from_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileSourceName.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileSourceName, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonConfigFileSourceName.check_attributes_conformity() == False

        self.failedUpdateJsonConfigFileSourceName.lock()
        assert self.failedUpdateJsonConfigFileSourceName.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileSourceName.from_dict(data) == False