"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedUpdateBytesConfigFileTags import *

class Test_failedUpdateBytesConfigFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileTags

            attribute:
                failedUpdateBytesConfigFileTags: class to test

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
        self.failedUpdateBytesConfigFileTags = FailedUpdateBytesConfigFileTags(
            id=1,
            tagAction="update",
            targetTag="critical",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileTagsError",
            event="failed update bytes config file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFileTags, FailedUpdateBytesConfigFileTags)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, Error)
        assert isinstance(self.failedUpdateBytesConfigFileTags, Event)
        assert isinstance(self.failedUpdateBytesConfigFileTags, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileTags, Exception)

        assert self.failedUpdateBytesConfigFileTags.id == 1
        assert self.failedUpdateBytesConfigFileTags.tagAction == "update"
        assert self.failedUpdateBytesConfigFileTags.targetTag == "critical"
        assert self.failedUpdateBytesConfigFileTags.targetId == 42
        assert self.failedUpdateBytesConfigFileTags.eventType == "bytesConfigFileTagsError"
        assert self.failedUpdateBytesConfigFileTags.event == "failed update bytes config file tags"
        assert self.failedUpdateBytesConfigFileTags.eventCode == 500
        assert self.failedUpdateBytesConfigFileTags.classType == "FailedUpdateBytesConfigFileTags"
        assert self.failedUpdateBytesConfigFileTags.className == "FailedUpdateBytesConfigFileTags"
        assert self.failedUpdateBytesConfigFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileTagsError"
        assert defaultErr.event == "failed update bytes config file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileTags):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileTags.to_dict()
        createdError = FailedUpdateBytesConfigFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileTags.to_json()
        createdError = FailedUpdateBytesConfigFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileTags.to_bytes()
        createdError = FailedUpdateBytesConfigFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateBytesConfigFileTags.set_target_from_file, self.failedUpdateBytesConfigFileTags.set_target_from_instance):
            self.failedUpdateBytesConfigFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTags.targetId == 55
            assert self.failedUpdateBytesConfigFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileTags.targetClassId == 12
            assert self.failedUpdateBytesConfigFileTags.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFileTags.targetId == 55
            assert self.failedUpdateBytesConfigFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFileTags.lock()
        assert self.failedUpdateBytesConfigFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileTags.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateBytesConfigFileTags.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileTags.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileTags.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileTags.targetId == 43
        assert self.failedUpdateBytesConfigFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileTags(
            targetTag="_identity",
            tagAction="update_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed update bytes config file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update bytes config file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file tags error_identity",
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
                FailedUpdateBytesConfigFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileTags.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateBytesConfigFileTags, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesFileTagsError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FailedUpdateBytesFileTags)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, ConfigFileTagsError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, FailedUpdateConfigFileTags)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTags, BytesConfigFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileTags.set_target_from_file, self.failedUpdateBytesConfigFileTags.set_target_from_instance):
            self.failedUpdateBytesConfigFileTags.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTags.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileTags.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileTags.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileTags.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileTags()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileTags, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileTags, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileTags, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileTags, attrName)
            assert getattr(self.failedUpdateBytesConfigFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileTags.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileTags.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileTags) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileTags.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileTags.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileTags.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileTags
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileTags.set_target_from_file, self.failedUpdateBytesConfigFileTags.set_target_from_instance):
            self.failedUpdateBytesConfigFileTags.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTags.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileTags.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileTags.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileTags.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileTags()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTags(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileTags, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileTags, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileTags, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileTags, attrName)
            assert getattr(self.failedUpdateBytesConfigFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileTags.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileTags.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileTags) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileTags.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileTags.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileTags.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileTags
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFileTags.to_dict()
        checksum = self.failedUpdateBytesConfigFileTags.checksum

        assert self.failedUpdateBytesConfigFileTags.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileTags.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileTags.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileTags.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileTags, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileTags.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileTags, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileTags.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileTags, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileTags.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileTags.lock()
        assert self.failedUpdateBytesConfigFileTags.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileTags.from_dict(data) == False