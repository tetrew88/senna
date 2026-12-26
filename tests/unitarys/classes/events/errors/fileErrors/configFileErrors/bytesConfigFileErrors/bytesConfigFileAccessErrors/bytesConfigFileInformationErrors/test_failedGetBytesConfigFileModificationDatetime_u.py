"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileModificationDatetime import *

class Test_failedGetBytesConfigFileModificationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileModificationDatetime

            attribute:
                failedGetBytesConfigFileModificationDatetime: class to test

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
        self.failedGetBytesConfigFileModificationDatetime = FailedGetBytesConfigFileModificationDatetime(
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
            event="failed get bytes config file modification datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileModificationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileModificationDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileModificationDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FailedGetBytesConfigFileModificationDatetime)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ClassError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, Error)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, Event)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, MainClass)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, Exception)

        assert self.failedGetBytesConfigFileModificationDatetime.id == 1
        assert self.failedGetBytesConfigFileModificationDatetime.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileModificationDatetime.accessType == "get"
        assert self.failedGetBytesConfigFileModificationDatetime.targetId == 42
        assert self.failedGetBytesConfigFileModificationDatetime.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileModificationDatetime.event == "failed get bytes config file modification datetime"
        assert self.failedGetBytesConfigFileModificationDatetime.eventCode == 500
        assert self.failedGetBytesConfigFileModificationDatetime.classType == "FailedGetBytesConfigFileModificationDatetime"
        assert self.failedGetBytesConfigFileModificationDatetime.className == "FailedGetBytesConfigFileModificationDatetime"
        assert self.failedGetBytesConfigFileModificationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileModificationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file modification datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileModificationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileModificationDatetime):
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
            FailedGetBytesConfigFileModificationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileModificationDatetime.to_dict()
        createdError = FailedGetBytesConfigFileModificationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileModificationDatetime)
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
            FailedGetBytesConfigFileModificationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileModificationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileModificationDatetime.to_json()
        createdError = FailedGetBytesConfigFileModificationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileModificationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileModificationDatetime.to_bytes()
        createdError = FailedGetBytesConfigFileModificationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileModificationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileModificationDatetime.set_target_from_file, self.failedGetBytesConfigFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileModificationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileModificationDatetime.targetId == 55
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassId == 12
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileModificationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileModificationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileModificationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileModificationDatetime.targetId == 55
            assert self.failedGetBytesConfigFileModificationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileModificationDatetime.lock()
        assert self.failedGetBytesConfigFileModificationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileModificationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileModificationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileModificationDatetime.update({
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
        assert self.failedGetBytesConfigFileModificationDatetime.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileModificationDatetime.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileModificationDatetime.targetFileSize == 88
        assert self.failedGetBytesConfigFileModificationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileModificationDatetime.targetId == 43
        assert self.failedGetBytesConfigFileModificationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileModificationDatetime(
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
            event="failed get bytes config file modification datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileModificationDatetime_identity",
            description="instance of failed get bytes config file modification datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileModificationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file modification datetime error_identity",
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
                FailedGetBytesConfigFileModificationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileModificationDatetime.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FailedGetFileModificationDatetime)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FailedGetBytesFileModificationDatetime)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, FailedGetConfigFileModificationDatetime)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileModificationDatetime, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileModificationDatetime.set_target_from_file, self.failedGetBytesConfigFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileModificationDatetime.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileModificationDatetime.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileModificationDatetime.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileModificationDatetime.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileModificationDatetime.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileModificationDatetime()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileModificationDatetime, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileModificationDatetime, attrName)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetBytesConfigFileModificationDatetime) == "class not conform"

            setattr(self.failedGetBytesConfigFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileModificationDatetime.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileModificationDatetime.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileModificationDatetime.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileModificationDatetime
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

        for setTarget in (self.failedGetBytesConfigFileModificationDatetime.set_target_from_file, self.failedGetBytesConfigFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesConfigFileModificationDatetime.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileModificationDatetime.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileModificationDatetime.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileModificationDatetime.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileModificationDatetime.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileModificationDatetime()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileModificationDatetime(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileModificationDatetime, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileModificationDatetime, attrName)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetBytesConfigFileModificationDatetime) == "class not conform"

            setattr(self.failedGetBytesConfigFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileModificationDatetime.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileModificationDatetime.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileModificationDatetime.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileModificationDatetime
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileModificationDatetime.to_dict()
        checksum = self.failedGetBytesConfigFileModificationDatetime.checksum

        assert self.failedGetBytesConfigFileModificationDatetime.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileModificationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileModificationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileModificationDatetime.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileModificationDatetime.checksum == checksum

        with mock.patch.object(FailedGetBytesFileModificationDatetime, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileModificationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileModificationDatetime, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileModificationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileModificationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileModificationDatetime.check_attributes_conformity() == False

        self.failedGetBytesConfigFileModificationDatetime.lock()
        assert self.failedGetBytesConfigFileModificationDatetime.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileModificationDatetime.from_dict(data) == False