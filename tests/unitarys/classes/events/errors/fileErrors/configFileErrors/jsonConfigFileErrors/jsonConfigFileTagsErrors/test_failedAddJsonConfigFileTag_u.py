"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedAddJsonConfigFileTag import *

class Test_failedAddJsonConfigFileTag_u(unittest.TestCase):
    """
        testing class of the FailedAddJsonConfigFileTag

            attribute:
                failedAddJsonConfigFileTag: class to test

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
        self.failedAddJsonConfigFileTag = FailedAddJsonConfigFileTag(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="jsonConfigFileTagsError",
            event="failed add json config file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddJsonConfigFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddJsonConfigFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddJsonConfigFileTag, FailedAddJsonConfigFileTag)
        assert isinstance(self.failedAddJsonConfigFileTag, FileTagsError)
        assert isinstance(self.failedAddJsonConfigFileTag, ClassTagsError)
        assert isinstance(self.failedAddJsonConfigFileTag, ClassTagsEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, ClassError)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonConfigFileError)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonConfigFileEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, ClassEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, Error)
        assert isinstance(self.failedAddJsonConfigFileTag, Event)
        assert isinstance(self.failedAddJsonConfigFileTag, MainClass)
        assert isinstance(self.failedAddJsonConfigFileTag, Exception)

        assert self.failedAddJsonConfigFileTag.id == 1
        assert self.failedAddJsonConfigFileTag.tagAction == "add"
        assert self.failedAddJsonConfigFileTag.targetTag == "critical"
        assert self.failedAddJsonConfigFileTag.targetId == 42
        assert self.failedAddJsonConfigFileTag.eventType == "jsonConfigFileTagsError"
        assert self.failedAddJsonConfigFileTag.event == "failed add json config file tag"
        assert self.failedAddJsonConfigFileTag.eventCode == 500
        assert self.failedAddJsonConfigFileTag.classType == "FailedAddJsonConfigFileTag"
        assert self.failedAddJsonConfigFileTag.className == "FailedAddJsonConfigFileTag"
        assert self.failedAddJsonConfigFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddJsonConfigFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileTagsError"
        assert defaultErr.event == "failed add json config file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddJsonConfigFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddJsonConfigFileTag):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            FailedAddJsonConfigFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddJsonConfigFileTag.to_dict()
        createdError = FailedAddJsonConfigFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddJsonConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonConfigFileTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddJsonConfigFileTag.to_json()
        createdError = FailedAddJsonConfigFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddJsonConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonConfigFileTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddJsonConfigFileTag.to_bytes()
        createdError = FailedAddJsonConfigFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddJsonConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddJsonConfigFileTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddJsonConfigFileTag.set_target_from_file, self.failedAddJsonConfigFileTag.set_target_from_instance):
            self.failedAddJsonConfigFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAddJsonConfigFileTag.targetId == 55
            assert self.failedAddJsonConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddJsonConfigFileTag.targetClassName == "CustomFile"
            assert self.failedAddJsonConfigFileTag.targetClassId == 12
            assert self.failedAddJsonConfigFileTag.targetClassCode == 0x120
            assert self.failedAddJsonConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddJsonConfigFileTag.targetFileName == sourceFile.fileName
            assert self.failedAddJsonConfigFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedAddJsonConfigFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAddJsonConfigFileTag.targetId == 55
            assert self.failedAddJsonConfigFileTag.targetFileSize == sourceFile.fileSize

        self.failedAddJsonConfigFileTag.lock()
        assert self.failedAddJsonConfigFileTag.set_target_from_file(sourceFile) == False
        assert self.failedAddJsonConfigFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAddJsonConfigFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAddJsonConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAddJsonConfigFileTag.update({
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
        assert self.failedAddJsonConfigFileTag.targetFilePath == "data/updated.json"
        assert self.failedAddJsonConfigFileTag.targetFileName == "updated.json"
        assert self.failedAddJsonConfigFileTag.targetFileSize == 88
        assert self.failedAddJsonConfigFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAddJsonConfigFileTag.targetId == 43
        assert self.failedAddJsonConfigFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddJsonConfigFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            eventType="fileTagsError_identity",
            event="failed add json config file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add json config file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add json config file tag error_identity",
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
                FailedAddJsonConfigFileTag.__init_from_dict__(instance.to_dict()),
                FailedAddJsonConfigFileTag.__init_from_json__(instance.to_json()),
                FailedAddJsonConfigFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAddJsonConfigFileTag, FileEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, FileError)
        assert isinstance(self.failedAddJsonConfigFileTag, FileTagsError)
        assert isinstance(self.failedAddJsonConfigFileTag, FailedAddFileTag)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonFileEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonFileError)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonFileTagsError)
        assert isinstance(self.failedAddJsonConfigFileTag, FailedAddJsonFileTag)
        assert isinstance(self.failedAddJsonConfigFileTag, ConfigFileEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, ConfigFileError)
        assert isinstance(self.failedAddJsonConfigFileTag, ConfigFileTagsError)
        assert isinstance(self.failedAddJsonConfigFileTag, FailedAddConfigFileTag)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonConfigFileEvent)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonConfigFileError)
        assert isinstance(self.failedAddJsonConfigFileTag, JsonConfigFileTagsError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedAddJsonConfigFileTag.set_target_from_file, self.failedAddJsonConfigFileTag.set_target_from_instance):
            self.failedAddJsonConfigFileTag.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedAddJsonConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddJsonConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddJsonConfigFileTag.targetJsonIsValid == True
            assert self.failedAddJsonConfigFileTag.targetJsonRootType == "object"
            assert self.failedAddJsonConfigFileTag.targetJsonLength == 2

            checksum = self.failedAddJsonConfigFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddJsonConfigFileTag.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedAddJsonConfigFileTag()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedAddJsonConfigFileTag, attrName, newValue)
            assert getattr(self.failedAddJsonConfigFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddJsonConfigFileTag, attrName, badValue)

            assert getattr(self.failedAddJsonConfigFileTag, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedAddJsonConfigFileTag, attrName)
            assert getattr(self.failedAddJsonConfigFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddJsonConfigFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddJsonConfigFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddJsonConfigFileTag.check_attributes_conformity() == False
            assert self.failedAddJsonConfigFileTag.to_dict() == {}
            assert str(self.failedAddJsonConfigFileTag) == "class not conform"

            setattr(self.failedAddJsonConfigFileTag, f"_{attrName}", goodValue)
            assert self.failedAddJsonConfigFileTag.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedAddJsonConfigFileTag.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedAddJsonConfigFileTag.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedAddJsonConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddJsonConfigFileTag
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

        for setTarget in (self.failedAddJsonConfigFileTag.set_target_from_file, self.failedAddJsonConfigFileTag.set_target_from_instance):
            self.failedAddJsonConfigFileTag.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedAddJsonConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddJsonConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddJsonConfigFileTag.targetConfigIsValid == True
            assert self.failedAddJsonConfigFileTag.targetConfigFormat == "json"
            assert self.failedAddJsonConfigFileTag.targetConfigIsComplete == True

            checksum = self.failedAddJsonConfigFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddJsonConfigFileTag.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedAddJsonConfigFileTag()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedAddJsonConfigFileTag(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedAddJsonConfigFileTag, attrName, newValue)
            assert getattr(self.failedAddJsonConfigFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddJsonConfigFileTag, attrName, badValue)

            assert getattr(self.failedAddJsonConfigFileTag, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAddJsonConfigFileTag, attrName)
            assert getattr(self.failedAddJsonConfigFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddJsonConfigFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddJsonConfigFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddJsonConfigFileTag.check_attributes_conformity() == False
            assert self.failedAddJsonConfigFileTag.to_dict() == {}
            assert str(self.failedAddJsonConfigFileTag) == "class not conform"

            setattr(self.failedAddJsonConfigFileTag, f"_{attrName}", goodValue)
            assert self.failedAddJsonConfigFileTag.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedAddJsonConfigFileTag.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedAddJsonConfigFileTag.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedAddJsonConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddJsonConfigFileTag
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedAddJsonConfigFileTag.to_dict()
        checksum = self.failedAddJsonConfigFileTag.checksum

        assert self.failedAddJsonConfigFileTag.update("not_a_dict") == False
        assert self.failedAddJsonConfigFileTag.update({"unknownKey": 1}) == False
        assert self.failedAddJsonConfigFileTag.from_dict("not_a_dict") == False
        assert self.failedAddJsonConfigFileTag.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedAddJsonConfigFileTag.checksum == checksum

        with mock.patch.object(FailedAddJsonFileTag, "to_dict", return_value=False):
            assert self.failedAddJsonConfigFileTag.to_dict() == {}
        with mock.patch.object(FailedAddJsonFileTag, "from_dict", return_value=False):
            assert self.failedAddJsonConfigFileTag.from_dict(data) == False
        with mock.patch.object(FailedAddJsonFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedAddJsonConfigFileTag.check_attributes_conformity() == False

        self.failedAddJsonConfigFileTag.lock()
        assert self.failedAddJsonConfigFileTag.update({"targetConfigIsValid": False}) == False
        assert self.failedAddJsonConfigFileTag.from_dict(data) == False