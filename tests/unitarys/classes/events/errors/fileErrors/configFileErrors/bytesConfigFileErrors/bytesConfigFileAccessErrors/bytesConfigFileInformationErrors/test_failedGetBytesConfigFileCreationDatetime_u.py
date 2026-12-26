"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileCreationDatetime import *

class Test_failedGetBytesConfigFileCreationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileCreationDatetime

            attribute:
                failedGetBytesConfigFileCreationDatetime: class to test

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
        self.failedGetBytesConfigFileCreationDatetime = FailedGetBytesConfigFileCreationDatetime(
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
            event="failed get bytes config file creation datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileCreationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileCreationDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileCreationDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FailedGetBytesConfigFileCreationDatetime)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ClassError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, Error)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, Event)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, MainClass)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, Exception)

        assert self.failedGetBytesConfigFileCreationDatetime.id == 1
        assert self.failedGetBytesConfigFileCreationDatetime.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileCreationDatetime.accessType == "get"
        assert self.failedGetBytesConfigFileCreationDatetime.targetId == 42
        assert self.failedGetBytesConfigFileCreationDatetime.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileCreationDatetime.event == "failed get bytes config file creation datetime"
        assert self.failedGetBytesConfigFileCreationDatetime.eventCode == 500
        assert self.failedGetBytesConfigFileCreationDatetime.classType == "FailedGetBytesConfigFileCreationDatetime"
        assert self.failedGetBytesConfigFileCreationDatetime.className == "FailedGetBytesConfigFileCreationDatetime"
        assert self.failedGetBytesConfigFileCreationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileCreationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file creation datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileCreationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileCreationDatetime):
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
            FailedGetBytesConfigFileCreationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileCreationDatetime.to_dict()
        createdError = FailedGetBytesConfigFileCreationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileCreationDatetime)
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
            FailedGetBytesConfigFileCreationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileCreationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileCreationDatetime.to_json()
        createdError = FailedGetBytesConfigFileCreationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileCreationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileCreationDatetime.to_bytes()
        createdError = FailedGetBytesConfigFileCreationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileCreationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileCreationDatetime.set_target_from_file, self.failedGetBytesConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileCreationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileCreationDatetime.targetId == 55
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassId == 12
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileCreationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileCreationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileCreationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileCreationDatetime.targetId == 55
            assert self.failedGetBytesConfigFileCreationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileCreationDatetime.lock()
        assert self.failedGetBytesConfigFileCreationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileCreationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileCreationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileCreationDatetime.update({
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
        assert self.failedGetBytesConfigFileCreationDatetime.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileCreationDatetime.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileCreationDatetime.targetFileSize == 88
        assert self.failedGetBytesConfigFileCreationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileCreationDatetime.targetId == 43
        assert self.failedGetBytesConfigFileCreationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileCreationDatetime(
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
            event="failed get bytes config file creation datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileCreationDatetime_identity",
            description="instance of failed get bytes config file creation datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileCreationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file creation datetime error_identity",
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
                FailedGetBytesConfigFileCreationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileCreationDatetime.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileCreationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FailedGetFileCreationDatetime)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FailedGetBytesFileCreationDatetime)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, FailedGetConfigFileCreationDatetime)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileCreationDatetime, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileCreationDatetime.set_target_from_file, self.failedGetBytesConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileCreationDatetime.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileCreationDatetime.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileCreationDatetime.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileCreationDatetime.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileCreationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileCreationDatetime.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileCreationDatetime()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileCreationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileCreationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileCreationDatetime, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileCreationDatetime, attrName)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileCreationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileCreationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileCreationDatetime.to_dict() == {}
            assert str(self.failedGetBytesConfigFileCreationDatetime) == "class not conform"

            setattr(self.failedGetBytesConfigFileCreationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileCreationDatetime.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileCreationDatetime.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileCreationDatetime.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileCreationDatetime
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

        for setTarget in (self.failedGetBytesConfigFileCreationDatetime.set_target_from_file, self.failedGetBytesConfigFileCreationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileCreationDatetime.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileCreationDatetime.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileCreationDatetime.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileCreationDatetime.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileCreationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileCreationDatetime.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileCreationDatetime()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileCreationDatetime(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileCreationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileCreationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileCreationDatetime, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileCreationDatetime, attrName)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileCreationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileCreationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileCreationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileCreationDatetime.to_dict() == {}
            assert str(self.failedGetBytesConfigFileCreationDatetime) == "class not conform"

            setattr(self.failedGetBytesConfigFileCreationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileCreationDatetime.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileCreationDatetime.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileCreationDatetime.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileCreationDatetime
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileCreationDatetime.to_dict()
        checksum = self.failedGetBytesConfigFileCreationDatetime.checksum

        assert self.failedGetBytesConfigFileCreationDatetime.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileCreationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileCreationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileCreationDatetime.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileCreationDatetime.checksum == checksum

        with mock.patch.object(FailedGetBytesFileCreationDatetime, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileCreationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileCreationDatetime, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileCreationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileCreationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileCreationDatetime.check_attributes_conformity() == False

        self.failedGetBytesConfigFileCreationDatetime.lock()
        assert self.failedGetBytesConfigFileCreationDatetime.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileCreationDatetime.from_dict(data) == False