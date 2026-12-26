"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileName import *

class Test_failedGetBytesConfigFileName_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileName

            attribute:
                failedGetBytesConfigFileName: class to test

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
        self.failedGetBytesConfigFileName = FailedGetBytesConfigFileName(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="bytesConfigFileInformationError",
            event="failed get bytes config file name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesConfigFileName, FailedGetBytesConfigFileName)
        assert isinstance(self.failedGetBytesConfigFileName, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileName, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileName, ClassError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileName, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileName, Error)
        assert isinstance(self.failedGetBytesConfigFileName, Event)
        assert isinstance(self.failedGetBytesConfigFileName, MainClass)
        assert isinstance(self.failedGetBytesConfigFileName, Exception)

        assert self.failedGetBytesConfigFileName.id == 1
        assert self.failedGetBytesConfigFileName.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileName.accessType == "get"
        assert self.failedGetBytesConfigFileName.targetId == 42
        assert self.failedGetBytesConfigFileName.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileName.event == "failed get bytes config file name"
        assert self.failedGetBytesConfigFileName.eventCode == 500
        assert self.failedGetBytesConfigFileName.classType == "FailedGetBytesConfigFileName"
        assert self.failedGetBytesConfigFileName.className == "FailedGetBytesConfigFileName"
        assert self.failedGetBytesConfigFileName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileName):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedGetBytesConfigFileName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileName.to_dict()
        createdError = FailedGetBytesConfigFileName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileName.to_json()
        createdError = FailedGetBytesConfigFileName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileName.to_bytes()
        createdError = FailedGetBytesConfigFileName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileName.set_target_from_file, self.failedGetBytesConfigFileName.set_target_from_instance):
            self.failedGetBytesConfigFileName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileName.targetId == 55
            assert self.failedGetBytesConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileName.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileName.targetClassId == 12
            assert self.failedGetBytesConfigFileName.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileName.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileName.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileName.targetId == 55
            assert self.failedGetBytesConfigFileName.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileName.lock()
        assert self.failedGetBytesConfigFileName.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileName.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileName.update({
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
        assert self.failedGetBytesConfigFileName.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileName.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileName.targetFileSize == 88
        assert self.failedGetBytesConfigFileName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileName.targetId == 43
        assert self.failedGetBytesConfigFileName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileName(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get bytes config file name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileName_identity",
            description="instance of failed get bytes config file name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file name error_identity",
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
                FailedGetBytesConfigFileName.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileName.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileName, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileName, FileError)
        assert isinstance(self.failedGetBytesConfigFileName, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileName, FailedGetFileName)
        assert isinstance(self.failedGetBytesConfigFileName, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileName, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileName, FailedGetBytesFileName)
        assert isinstance(self.failedGetBytesConfigFileName, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileName, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileName, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileName, FailedGetConfigFileName)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileName, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileName.set_target_from_file, self.failedGetBytesConfigFileName.set_target_from_instance):
            self.failedGetBytesConfigFileName.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileName.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileName.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileName.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileName.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileName()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileName, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileName, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileName, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileName, attrName)
            assert getattr(self.failedGetBytesConfigFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileName.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileName.to_dict() == {}
            assert str(self.failedGetBytesConfigFileName) == "class not conform"

            setattr(self.failedGetBytesConfigFileName, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileName.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileName.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileName.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileName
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

        for setTarget in (self.failedGetBytesConfigFileName.set_target_from_file, self.failedGetBytesConfigFileName.set_target_from_instance):
            self.failedGetBytesConfigFileName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileName.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileName.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileName.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileName, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileName, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileName, attrName)
            assert getattr(self.failedGetBytesConfigFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileName.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileName.to_dict() == {}
            assert str(self.failedGetBytesConfigFileName) == "class not conform"

            setattr(self.failedGetBytesConfigFileName, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileName.to_dict()
        checksum = self.failedGetBytesConfigFileName.checksum

        assert self.failedGetBytesConfigFileName.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileName.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileName.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileName.checksum == checksum

        with mock.patch.object(FailedGetBytesFileName, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileName.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileName, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileName.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileName, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileName.check_attributes_conformity() == False

        self.failedGetBytesConfigFileName.lock()
        assert self.failedGetBytesConfigFileName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileName.from_dict(data) == False