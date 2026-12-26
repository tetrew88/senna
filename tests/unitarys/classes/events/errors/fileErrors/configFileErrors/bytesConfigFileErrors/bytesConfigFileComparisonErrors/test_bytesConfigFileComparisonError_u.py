"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.bytesConfigFileComparisonError import *

class Test_bytesConfigFileComparisonError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileComparisonError

            attribute:
                bytesConfigFileComparisonError: class to test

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
        self.bytesConfigFileComparisonError = BytesConfigFileComparisonError(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="bytesConfigFileComparisonError",
            event="bytes config file comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileComparisonError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileComparisonErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileComparisonError, BytesConfigFileComparisonError)
        assert isinstance(self.bytesConfigFileComparisonError, ClassComparisonError)
        assert isinstance(self.bytesConfigFileComparisonError, ClassComparisonEvent)
        assert isinstance(self.bytesConfigFileComparisonError, ClassError)
        assert isinstance(self.bytesConfigFileComparisonError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileComparisonError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileComparisonError, ClassEvent)
        assert isinstance(self.bytesConfigFileComparisonError, Error)
        assert isinstance(self.bytesConfigFileComparisonError, Event)
        assert isinstance(self.bytesConfigFileComparisonError, MainClass)
        assert isinstance(self.bytesConfigFileComparisonError, Exception)

        assert self.bytesConfigFileComparisonError.id == 1
        assert self.bytesConfigFileComparisonError.comparedId == 99
        assert self.bytesConfigFileComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.bytesConfigFileComparisonError.targetId == 42
        assert self.bytesConfigFileComparisonError.eventType == "bytesConfigFileComparisonError"
        assert self.bytesConfigFileComparisonError.event == "bytes config file comparison error"
        assert self.bytesConfigFileComparisonError.eventCode == 500
        assert self.bytesConfigFileComparisonError.classType == "BytesConfigFileComparisonError"
        assert self.bytesConfigFileComparisonError.className == "BytesConfigFileComparisonError"
        assert self.bytesConfigFileComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileComparisonError"
        assert defaultErr.event == "bytes config file comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileComparisonError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            BytesConfigFileComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileComparisonError.to_dict()
        createdError = BytesConfigFileComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileComparisonError)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileComparisonError.to_json()
        createdError = BytesConfigFileComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileComparisonError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileComparisonError.to_bytes()
        createdError = BytesConfigFileComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileComparisonError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesConfigFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileComparisonError.set_target_from_file, self.bytesConfigFileComparisonError.set_target_from_instance):
            self.bytesConfigFileComparisonError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonError.targetId == 55
            assert self.bytesConfigFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonError.targetClassName == "CustomFile"
            assert self.bytesConfigFileComparisonError.targetClassId == 12
            assert self.bytesConfigFileComparisonError.targetClassCode == 0x120
            assert self.bytesConfigFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileComparisonError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileComparisonError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileComparisonError.targetId == 55
            assert self.bytesConfigFileComparisonError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileComparisonError.lock()
        assert self.bytesConfigFileComparisonError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileComparisonError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileComparisonError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileComparisonError.update({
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
        assert self.bytesConfigFileComparisonError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileComparisonError.targetFileName == "updated.bin"
        assert self.bytesConfigFileComparisonError.targetFileSize == 88
        assert self.bytesConfigFileComparisonError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileComparisonError.targetId == 43
        assert self.bytesConfigFileComparisonError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileComparisonError, attrName, new=badValue):
                assert self.bytesConfigFileComparisonError.check_attributes_conformity() == False
                assert self.bytesConfigFileComparisonError.to_dict() == {}
                assert str(self.bytesConfigFileComparisonError) == "class not conform"

        with patch.object(ClassComparisonError, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileComparisonError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileComparisonError.to_dict()
        checksum = self.bytesConfigFileComparisonError.checksum

        assert self.bytesConfigFileComparisonError.update(False) == False
        assert self.bytesConfigFileComparisonError.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileComparisonError.from_dict(False) == False
        assert self.bytesConfigFileComparisonError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileComparisonError, 'from_dict', return_value=False):
            assert self.bytesConfigFileComparisonError.from_dict(data) == False

        with patch.object(BytesFileComparisonError, 'to_dict', return_value=False):
            assert self.bytesConfigFileComparisonError.to_dict() == {}

        assert self.bytesConfigFileComparisonError.checksum == checksum

        self.bytesConfigFileComparisonError.lock()
        checksum = self.bytesConfigFileComparisonError.checksum
        assert self.bytesConfigFileComparisonError.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileComparisonError.from_dict(data) == False
        assert self.bytesConfigFileComparisonError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileComparisonError(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="bytes config file comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileComparisonError_identity",
            description="instance of bytes config file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file comparison error of the core_identity",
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
                BytesConfigFileComparisonError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileComparisonError.__init_from_json__(instance.to_json()),
                BytesConfigFileComparisonError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileComparisonError, FileEvent)
        assert isinstance(self.bytesConfigFileComparisonError, FileError)
        assert isinstance(self.bytesConfigFileComparisonError, FileComparisonError)
        assert isinstance(self.bytesConfigFileComparisonError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileComparisonError, BytesFileError)
        assert isinstance(self.bytesConfigFileComparisonError, BytesFileComparisonError)
        assert isinstance(self.bytesConfigFileComparisonError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileComparisonError, ConfigFileError)
        assert isinstance(self.bytesConfigFileComparisonError, ConfigFileComparisonError)
        assert isinstance(self.bytesConfigFileComparisonError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileComparisonError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileComparisonError.set_target_from_file, self.bytesConfigFileComparisonError.set_target_from_instance):
            self.bytesConfigFileComparisonError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileComparisonError.targetBytesFormat == "png"
            assert self.bytesConfigFileComparisonError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileComparisonError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileComparisonError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileComparisonError, attrName, newValue)
            assert getattr(self.bytesConfigFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileComparisonError, attrName, badValue)

            assert getattr(self.bytesConfigFileComparisonError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileComparisonError, attrName)
            assert getattr(self.bytesConfigFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == False
            assert self.bytesConfigFileComparisonError.to_dict() == {}
            assert str(self.bytesConfigFileComparisonError) == "class not conform"

            setattr(self.bytesConfigFileComparisonError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileComparisonError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileComparisonError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileComparisonError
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

        for setTarget in (self.bytesConfigFileComparisonError.set_target_from_file, self.bytesConfigFileComparisonError.set_target_from_instance):
            self.bytesConfigFileComparisonError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileComparisonError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileComparisonError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileComparisonError.targetConfigIsValid == True
            assert self.bytesConfigFileComparisonError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileComparisonError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileComparisonError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileComparisonError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileComparisonError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileComparisonError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileComparisonError, attrName, newValue)
            assert getattr(self.bytesConfigFileComparisonError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileComparisonError, attrName, badValue)

            assert getattr(self.bytesConfigFileComparisonError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileComparisonError, attrName)
            assert getattr(self.bytesConfigFileComparisonError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileComparisonError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileComparisonError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == False
            assert self.bytesConfigFileComparisonError.to_dict() == {}
            assert str(self.bytesConfigFileComparisonError) == "class not conform"

            setattr(self.bytesConfigFileComparisonError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileComparisonError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileComparisonError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileComparisonError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileComparisonError.to_dict()
        checksum = self.bytesConfigFileComparisonError.checksum

        assert self.bytesConfigFileComparisonError.update("not_a_dict") == False
        assert self.bytesConfigFileComparisonError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileComparisonError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileComparisonError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileComparisonError.checksum == checksum

        with mock.patch.object(BytesFileComparisonError, "to_dict", return_value=False):
            assert self.bytesConfigFileComparisonError.to_dict() == {}
        with mock.patch.object(BytesFileComparisonError, "from_dict", return_value=False):
            assert self.bytesConfigFileComparisonError.from_dict(data) == False
        with mock.patch.object(BytesFileComparisonError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileComparisonError.check_attributes_conformity() == False

        self.bytesConfigFileComparisonError.lock()
        assert self.bytesConfigFileComparisonError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileComparisonError.from_dict(data) == False