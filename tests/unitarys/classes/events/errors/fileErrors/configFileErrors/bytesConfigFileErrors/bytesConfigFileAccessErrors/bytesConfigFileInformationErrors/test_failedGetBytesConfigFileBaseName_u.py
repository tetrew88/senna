"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileBaseName import *

class Test_failedGetBytesConfigFileBaseName_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileBaseName

            attribute:
                failedGetBytesConfigFileBaseName: class to test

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
        self.failedGetBytesConfigFileBaseName = FailedGetBytesConfigFileBaseName(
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
            event="failed get bytes config file base name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileBaseName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileBaseName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileBaseNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesConfigFileBaseName, FailedGetBytesConfigFileBaseName)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ClassError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, Error)
        assert isinstance(self.failedGetBytesConfigFileBaseName, Event)
        assert isinstance(self.failedGetBytesConfigFileBaseName, MainClass)
        assert isinstance(self.failedGetBytesConfigFileBaseName, Exception)

        assert self.failedGetBytesConfigFileBaseName.id == 1
        assert self.failedGetBytesConfigFileBaseName.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileBaseName.accessType == "get"
        assert self.failedGetBytesConfigFileBaseName.targetId == 42
        assert self.failedGetBytesConfigFileBaseName.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileBaseName.event == "failed get bytes config file base name"
        assert self.failedGetBytesConfigFileBaseName.eventCode == 500
        assert self.failedGetBytesConfigFileBaseName.classType == "FailedGetBytesConfigFileBaseName"
        assert self.failedGetBytesConfigFileBaseName.className == "FailedGetBytesConfigFileBaseName"
        assert self.failedGetBytesConfigFileBaseName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileBaseName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file base name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileBaseName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileBaseName):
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
            FailedGetBytesConfigFileBaseName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileBaseName.to_dict()
        createdError = FailedGetBytesConfigFileBaseName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileBaseName)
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
            FailedGetBytesConfigFileBaseName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileBaseName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileBaseName.to_json()
        createdError = FailedGetBytesConfigFileBaseName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileBaseName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileBaseName.to_bytes()
        createdError = FailedGetBytesConfigFileBaseName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileBaseName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileBaseName.set_target_from_file, self.failedGetBytesConfigFileBaseName.set_target_from_instance):
            self.failedGetBytesConfigFileBaseName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileBaseName.targetId == 55
            assert self.failedGetBytesConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileBaseName.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileBaseName.targetClassId == 12
            assert self.failedGetBytesConfigFileBaseName.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileBaseName.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileBaseName.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileBaseName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileBaseName.targetId == 55
            assert self.failedGetBytesConfigFileBaseName.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileBaseName.lock()
        assert self.failedGetBytesConfigFileBaseName.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileBaseName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileBaseName.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileBaseName.update({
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
        assert self.failedGetBytesConfigFileBaseName.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileBaseName.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileBaseName.targetFileSize == 88
        assert self.failedGetBytesConfigFileBaseName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileBaseName.targetId == 43
        assert self.failedGetBytesConfigFileBaseName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileBaseName(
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
            event="failed get bytes config file base name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileBaseName_identity",
            description="instance of failed get bytes config file base name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileBaseName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file base name error_identity",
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
                FailedGetBytesConfigFileBaseName.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileBaseName.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileBaseName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FailedGetFileBaseName)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FailedGetBytesFileBaseName)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, FailedGetConfigFileBaseName)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileBaseName, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileBaseName.set_target_from_file, self.failedGetBytesConfigFileBaseName.set_target_from_instance):
            self.failedGetBytesConfigFileBaseName.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileBaseName.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileBaseName.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileBaseName.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileBaseName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileBaseName.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileBaseName()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileBaseName, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileBaseName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileBaseName, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileBaseName, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileBaseName, attrName)
            assert getattr(self.failedGetBytesConfigFileBaseName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileBaseName, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileBaseName, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileBaseName.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileBaseName.to_dict() == {}
            assert str(self.failedGetBytesConfigFileBaseName) == "class not conform"

            setattr(self.failedGetBytesConfigFileBaseName, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileBaseName.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileBaseName.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileBaseName.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileBaseName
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

        for setTarget in (self.failedGetBytesConfigFileBaseName.set_target_from_file, self.failedGetBytesConfigFileBaseName.set_target_from_instance):
            self.failedGetBytesConfigFileBaseName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileBaseName.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileBaseName.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileBaseName.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileBaseName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileBaseName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileBaseName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileBaseName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileBaseName, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileBaseName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileBaseName, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileBaseName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileBaseName, attrName)
            assert getattr(self.failedGetBytesConfigFileBaseName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileBaseName, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileBaseName, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileBaseName.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileBaseName.to_dict() == {}
            assert str(self.failedGetBytesConfigFileBaseName) == "class not conform"

            setattr(self.failedGetBytesConfigFileBaseName, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileBaseName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileBaseName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileBaseName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileBaseName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileBaseName.to_dict()
        checksum = self.failedGetBytesConfigFileBaseName.checksum

        assert self.failedGetBytesConfigFileBaseName.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileBaseName.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileBaseName.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileBaseName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileBaseName.checksum == checksum

        with mock.patch.object(FailedGetBytesFileBaseName, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileBaseName.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileBaseName, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileBaseName.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileBaseName, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileBaseName.check_attributes_conformity() == False

        self.failedGetBytesConfigFileBaseName.lock()
        assert self.failedGetBytesConfigFileBaseName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileBaseName.from_dict(data) == False