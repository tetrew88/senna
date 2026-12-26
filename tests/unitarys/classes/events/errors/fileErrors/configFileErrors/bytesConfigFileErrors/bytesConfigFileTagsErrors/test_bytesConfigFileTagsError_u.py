"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.bytesConfigFileTagsError import *

class Test_bytesConfigFileTagsError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsError

            attribute:
                bytesConfigFileTagsError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesConfigFileTagsError = BytesConfigFileTagsError(
            id=1,
            tagAction="add",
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
            event="bytes config file tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileTagsError, BytesConfigFileTagsError)
        assert isinstance(self.bytesConfigFileTagsError, ClassTagsError)
        assert isinstance(self.bytesConfigFileTagsError, ClassTagsEvent)
        assert isinstance(self.bytesConfigFileTagsError, ClassError)
        assert isinstance(self.bytesConfigFileTagsError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileTagsError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsError, ClassEvent)
        assert isinstance(self.bytesConfigFileTagsError, Error)
        assert isinstance(self.bytesConfigFileTagsError, Event)
        assert isinstance(self.bytesConfigFileTagsError, MainClass)
        assert isinstance(self.bytesConfigFileTagsError, Exception)

        assert self.bytesConfigFileTagsError.id == 1
        assert self.bytesConfigFileTagsError.tagAction == "add"
        assert self.bytesConfigFileTagsError.targetTag == "critical"
        assert self.bytesConfigFileTagsError.targetId == 42
        assert self.bytesConfigFileTagsError.eventType == "bytesConfigFileTagsError"
        assert self.bytesConfigFileTagsError.event == "bytes config file tags error"
        assert self.bytesConfigFileTagsError.eventCode == 500
        assert self.bytesConfigFileTagsError.classType == "BytesConfigFileTagsError"
        assert self.bytesConfigFileTagsError.className == "BytesConfigFileTagsError"
        assert self.bytesConfigFileTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileTagsError"
        assert defaultErr.event == "bytes config file tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileTagsError):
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
            BytesConfigFileTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileTagsError.to_dict()
        createdError = BytesConfigFileTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileTagsError.to_json()
        createdError = BytesConfigFileTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileTagsError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileTagsError.to_bytes()
        createdError = BytesConfigFileTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileTagsError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesConfigFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileTagsError.set_target_from_file, self.bytesConfigFileTagsError.set_target_from_instance):
            self.bytesConfigFileTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsError.targetId == 55
            assert self.bytesConfigFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsError.targetClassName == "CustomFile"
            assert self.bytesConfigFileTagsError.targetClassId == 12
            assert self.bytesConfigFileTagsError.targetClassCode == 0x120
            assert self.bytesConfigFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileTagsError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileTagsError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileTagsError.targetId == 55
            assert self.bytesConfigFileTagsError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileTagsError.lock()
        assert self.bytesConfigFileTagsError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileTagsError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileTagsError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileTagsError.update({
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
        assert self.bytesConfigFileTagsError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileTagsError.targetFileName == "updated.bin"
        assert self.bytesConfigFileTagsError.targetFileSize == 88
        assert self.bytesConfigFileTagsError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileTagsError.targetId == 43
        assert self.bytesConfigFileTagsError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileTagsError, attrName, new=badValue):
                assert self.bytesConfigFileTagsError.check_attributes_conformity() == False
                assert self.bytesConfigFileTagsError.to_dict() == {}
                assert str(self.bytesConfigFileTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileTagsError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileTagsError.to_dict()
        checksum = self.bytesConfigFileTagsError.checksum

        assert self.bytesConfigFileTagsError.update(False) == False
        assert self.bytesConfigFileTagsError.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileTagsError.from_dict(False) == False
        assert self.bytesConfigFileTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileTagsError, 'from_dict', return_value=False):
            assert self.bytesConfigFileTagsError.from_dict(data) == False

        with patch.object(BytesFileTagsError, 'to_dict', return_value=False):
            assert self.bytesConfigFileTagsError.to_dict() == {}

        assert self.bytesConfigFileTagsError.checksum == checksum

        self.bytesConfigFileTagsError.lock()
        checksum = self.bytesConfigFileTagsError.checksum
        assert self.bytesConfigFileTagsError.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileTagsError.from_dict(data) == False
        assert self.bytesConfigFileTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            event="bytes config file tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileTagsError_identity",
            description="instance of bytes config file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file tags error of the core_identity",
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
                BytesConfigFileTagsError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileTagsError.__init_from_json__(instance.to_json()),
                BytesConfigFileTagsError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileTagsError, FileEvent)
        assert isinstance(self.bytesConfigFileTagsError, FileError)
        assert isinstance(self.bytesConfigFileTagsError, FileTagsError)
        assert isinstance(self.bytesConfigFileTagsError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileTagsError, BytesFileError)
        assert isinstance(self.bytesConfigFileTagsError, BytesFileTagsError)
        assert isinstance(self.bytesConfigFileTagsError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsError, ConfigFileError)
        assert isinstance(self.bytesConfigFileTagsError, ConfigFileTagsError)
        assert isinstance(self.bytesConfigFileTagsError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTagsError.set_target_from_file, self.bytesConfigFileTagsError.set_target_from_instance):
            self.bytesConfigFileTagsError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileTagsError.targetBytesFormat == "png"
            assert self.bytesConfigFileTagsError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileTagsError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsError, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsError, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsError, attrName)
            assert getattr(self.bytesConfigFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsError.to_dict() == {}
            assert str(self.bytesConfigFileTagsError) == "class not conform"

            setattr(self.bytesConfigFileTagsError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileTagsError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileTagsError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsError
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

        for setTarget in (self.bytesConfigFileTagsError.set_target_from_file, self.bytesConfigFileTagsError.set_target_from_instance):
            self.bytesConfigFileTagsError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsError.targetConfigIsValid == True
            assert self.bytesConfigFileTagsError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileTagsError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileTagsError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsError, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsError, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsError, attrName)
            assert getattr(self.bytesConfigFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsError.to_dict() == {}
            assert str(self.bytesConfigFileTagsError) == "class not conform"

            setattr(self.bytesConfigFileTagsError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileTagsError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileTagsError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileTagsError.to_dict()
        checksum = self.bytesConfigFileTagsError.checksum

        assert self.bytesConfigFileTagsError.update("not_a_dict") == False
        assert self.bytesConfigFileTagsError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileTagsError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileTagsError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsError.checksum == checksum

        with mock.patch.object(BytesFileTagsError, "to_dict", return_value=False):
            assert self.bytesConfigFileTagsError.to_dict() == {}
        with mock.patch.object(BytesFileTagsError, "from_dict", return_value=False):
            assert self.bytesConfigFileTagsError.from_dict(data) == False
        with mock.patch.object(BytesFileTagsError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileTagsError.check_attributes_conformity() == False

        self.bytesConfigFileTagsError.lock()
        assert self.bytesConfigFileTagsError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsError.from_dict(data) == False