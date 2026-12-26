"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileSymlink import *

class Test_failedCheckBytesConfigFileSymlink_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileSymlink

            attribute:
                failedCheckBytesConfigFileSymlink: class to test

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
        self.failedCheckBytesConfigFileSymlink = FailedCheckBytesConfigFileSymlink(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check bytes config file symlink",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesConfigFileSymlink",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesConfigFileSymlink",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileSymlinkTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FailedCheckBytesConfigFileSymlink)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ClassAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ClassError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ClassEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, Error)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, Event)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, MainClass)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, Exception)

        assert self.failedCheckBytesConfigFileSymlink.id == 1
        assert self.failedCheckBytesConfigFileSymlink.accessorName == "testAccessor"
        assert self.failedCheckBytesConfigFileSymlink.accessType == "check"
        assert self.failedCheckBytesConfigFileSymlink.targetId == 42
        assert self.failedCheckBytesConfigFileSymlink.eventType == "bytesConfigFileInformationError"
        assert self.failedCheckBytesConfigFileSymlink.event == "failed check bytes config file symlink"
        assert self.failedCheckBytesConfigFileSymlink.eventCode == 500
        assert self.failedCheckBytesConfigFileSymlink.classType == "FailedCheckBytesConfigFileSymlink"
        assert self.failedCheckBytesConfigFileSymlink.className == "FailedCheckBytesConfigFileSymlink"
        assert self.failedCheckBytesConfigFileSymlink.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesConfigFileSymlink(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed check bytes config file symlink"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesConfigFileSymlink"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesConfigFileSymlink):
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
            FailedCheckBytesConfigFileSymlink(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesConfigFileSymlink.to_dict()
        createdError = FailedCheckBytesConfigFileSymlink.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesConfigFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileSymlink.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesConfigFileSymlink.to_json()
        createdError = FailedCheckBytesConfigFileSymlink.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesConfigFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileSymlink.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesConfigFileSymlink.to_bytes()
        createdError = FailedCheckBytesConfigFileSymlink.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesConfigFileSymlink)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileSymlink.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesConfigFileSymlink.set_target_from_file, self.failedCheckBytesConfigFileSymlink.set_target_from_instance):
            self.failedCheckBytesConfigFileSymlink.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileSymlink.targetId == 55
            assert self.failedCheckBytesConfigFileSymlink.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileSymlink.targetClassName == "CustomFile"
            assert self.failedCheckBytesConfigFileSymlink.targetClassId == 12
            assert self.failedCheckBytesConfigFileSymlink.targetClassCode == 0x120
            assert self.failedCheckBytesConfigFileSymlink.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileSymlink.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesConfigFileSymlink.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesConfigFileSymlink.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesConfigFileSymlink.targetId == 55
            assert self.failedCheckBytesConfigFileSymlink.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesConfigFileSymlink.lock()
        assert self.failedCheckBytesConfigFileSymlink.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesConfigFileSymlink.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesConfigFileSymlink.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesConfigFileSymlink(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesConfigFileSymlink.update({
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
        assert self.failedCheckBytesConfigFileSymlink.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesConfigFileSymlink.targetFileName == "updated.bin"
        assert self.failedCheckBytesConfigFileSymlink.targetFileSize == 88
        assert self.failedCheckBytesConfigFileSymlink.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesConfigFileSymlink.targetId == 43
        assert self.failedCheckBytesConfigFileSymlink.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesConfigFileSymlink(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check bytes config file symlink_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check bytes config file symlink error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes config file symlink error_identity",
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
                FailedCheckBytesConfigFileSymlink.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesConfigFileSymlink.__init_from_json__(instance.to_json()),
                FailedCheckBytesConfigFileSymlink.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FailedCheckFileSymlink)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesFileError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesFileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FailedCheckBytesFileSymlink)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ConfigFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, ConfigFileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, FailedCheckConfigFileSymlink)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileSymlink, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesConfigFileSymlink.set_target_from_file, self.failedCheckBytesConfigFileSymlink.set_target_from_instance):
            self.failedCheckBytesConfigFileSymlink.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileSymlink.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileSymlink.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileSymlink.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesConfigFileSymlink.targetBytesFormat == "png"
            assert self.failedCheckBytesConfigFileSymlink.targetBytesIsBinary == True

            checksum = self.failedCheckBytesConfigFileSymlink.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileSymlink.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesConfigFileSymlink()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileSymlink, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileSymlink, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileSymlink, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileSymlink, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileSymlink, attrName)
            assert getattr(self.failedCheckBytesConfigFileSymlink, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileSymlink, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileSymlink, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileSymlink.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileSymlink.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileSymlink) == "class not conform"

            setattr(self.failedCheckBytesConfigFileSymlink, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileSymlink.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileSymlink.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesConfigFileSymlink.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesConfigFileSymlink(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileSymlink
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

        for setTarget in (self.failedCheckBytesConfigFileSymlink.set_target_from_file, self.failedCheckBytesConfigFileSymlink.set_target_from_instance):
            self.failedCheckBytesConfigFileSymlink.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileSymlink.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileSymlink.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileSymlink.targetConfigIsValid == True
            assert self.failedCheckBytesConfigFileSymlink.targetConfigFormat == "bytes"
            assert self.failedCheckBytesConfigFileSymlink.targetConfigIsComplete == True

            checksum = self.failedCheckBytesConfigFileSymlink.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileSymlink.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckBytesConfigFileSymlink()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileSymlink(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileSymlink, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileSymlink, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileSymlink, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileSymlink, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileSymlink, attrName)
            assert getattr(self.failedCheckBytesConfigFileSymlink, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileSymlink, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileSymlink, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileSymlink.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileSymlink.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileSymlink) == "class not conform"

            setattr(self.failedCheckBytesConfigFileSymlink, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileSymlink.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileSymlink.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckBytesConfigFileSymlink.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckBytesConfigFileSymlink(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileSymlink
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckBytesConfigFileSymlink.to_dict()
        checksum = self.failedCheckBytesConfigFileSymlink.checksum

        assert self.failedCheckBytesConfigFileSymlink.update("not_a_dict") == False
        assert self.failedCheckBytesConfigFileSymlink.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesConfigFileSymlink.from_dict("not_a_dict") == False
        assert self.failedCheckBytesConfigFileSymlink.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileSymlink.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileSymlink, "to_dict", return_value=False):
            assert self.failedCheckBytesConfigFileSymlink.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileSymlink, "from_dict", return_value=False):
            assert self.failedCheckBytesConfigFileSymlink.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileSymlink, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesConfigFileSymlink.check_attributes_conformity() == False

        self.failedCheckBytesConfigFileSymlink.lock()
        assert self.failedCheckBytesConfigFileSymlink.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileSymlink.from_dict(data) == False