"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedUnregisterBytesFile import *

class Test_failedUnregisterBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterBytesFile

            attribute:
                failedUnregisterBytesFile: class to test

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
        self.failedUnregisterBytesFile = FailedUnregisterBytesFile(
            id=1,
            storageName="core_registry",
            storageAction="unregister",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileStorageError",
            event="failed unregister bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnregisterBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnregisterBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnregisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterBytesFile, FailedUnregisterBytesFile)
        assert isinstance(self.failedUnregisterBytesFile, FileStorageError)
        assert isinstance(self.failedUnregisterBytesFile, ClassStorageError)
        assert isinstance(self.failedUnregisterBytesFile, ClassStorageEvent)
        assert isinstance(self.failedUnregisterBytesFile, ClassError)
        assert isinstance(self.failedUnregisterBytesFile, BytesFileError)
        assert isinstance(self.failedUnregisterBytesFile, BytesFileEvent)
        assert isinstance(self.failedUnregisterBytesFile, ClassEvent)
        assert isinstance(self.failedUnregisterBytesFile, Error)
        assert isinstance(self.failedUnregisterBytesFile, Event)
        assert isinstance(self.failedUnregisterBytesFile, MainClass)
        assert isinstance(self.failedUnregisterBytesFile, Exception)

        assert self.failedUnregisterBytesFile.id == 1
        assert self.failedUnregisterBytesFile.storageName == "core_registry"
        assert self.failedUnregisterBytesFile.storageAction == "unregister"
        assert self.failedUnregisterBytesFile.targetId == 42
        assert self.failedUnregisterBytesFile.eventType == "bytesFileStorageError"
        assert self.failedUnregisterBytesFile.event == "failed unregister bytes file"
        assert self.failedUnregisterBytesFile.eventCode == 500
        assert self.failedUnregisterBytesFile.classType == "FailedUnregisterBytesFile"
        assert self.failedUnregisterBytesFile.className == "FailedUnregisterBytesFile"
        assert self.failedUnregisterBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnregisterBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "unregister"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStorageError"
        assert defaultErr.event == "failed unregister bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnregisterBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnregisterBytesFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterBytesFile.to_dict()
        createdError = FailedUnregisterBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnregisterBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "unregister"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnregisterBytesFile.to_json()
        createdError = FailedUnregisterBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnregisterBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnregisterBytesFile.to_bytes()
        createdError = FailedUnregisterBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnregisterBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterBytesFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUnregisterBytesFile.set_target_from_file, self.failedUnregisterBytesFile.set_target_from_instance):
            self.failedUnregisterBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterBytesFile.targetId == 55
            assert self.failedUnregisterBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterBytesFile.targetClassName == "CustomFile"
            assert self.failedUnregisterBytesFile.targetClassId == 12
            assert self.failedUnregisterBytesFile.targetClassCode == 0x120
            assert self.failedUnregisterBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterBytesFile.targetFileName == sourceFile.fileName
            assert self.failedUnregisterBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedUnregisterBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUnregisterBytesFile.targetId == 55
            assert self.failedUnregisterBytesFile.targetFileSize == sourceFile.fileSize

        self.failedUnregisterBytesFile.lock()
        assert self.failedUnregisterBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedUnregisterBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUnregisterBytesFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUnregisterBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUnregisterBytesFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUnregisterBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedUnregisterBytesFile.targetFileName == "updated.bin"
        assert self.failedUnregisterBytesFile.targetFileSize == 88
        assert self.failedUnregisterBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUnregisterBytesFile.targetId == 43
        assert self.failedUnregisterBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUnregisterBytesFile(
            storageName="_identity",
            storageAction="unregister_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileStorageError_identity",
            event="failed unregister file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUnregisterFile_identity",
            description="instance of failed unregister bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUnregisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed unregister bytes file error_identity",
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
                FailedUnregisterBytesFile.__init_from_dict__(instance.to_dict()),
                FailedUnregisterBytesFile.__init_from_json__(instance.to_json()),
                FailedUnregisterBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUnregisterBytesFile, FileEvent)
        assert isinstance(self.failedUnregisterBytesFile, FileError)
        assert isinstance(self.failedUnregisterBytesFile, FileStorageError)
        assert isinstance(self.failedUnregisterBytesFile, FailedUnregisterFile)
        assert isinstance(self.failedUnregisterBytesFile, BytesFileEvent)
        assert isinstance(self.failedUnregisterBytesFile, BytesFileError)
        assert isinstance(self.failedUnregisterBytesFile, BytesFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUnregisterBytesFile.set_target_from_file, self.failedUnregisterBytesFile.set_target_from_instance):
            self.failedUnregisterBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterBytesFile.targetBytesIsAnalyzed == True
            assert self.failedUnregisterBytesFile.targetBytesFormat == "png"
            assert self.failedUnregisterBytesFile.targetBytesIsBinary == True

            checksum = self.failedUnregisterBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnregisterBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUnregisterBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUnregisterBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUnregisterBytesFile, attrName, newValue)
            assert getattr(self.failedUnregisterBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterBytesFile, attrName, badValue)

            assert getattr(self.failedUnregisterBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUnregisterBytesFile, attrName)
            assert getattr(self.failedUnregisterBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnregisterBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnregisterBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnregisterBytesFile.check_attributes_conformity() == False
            assert self.failedUnregisterBytesFile.to_dict() == {}
            assert str(self.failedUnregisterBytesFile) == "class not conform"

            setattr(self.failedUnregisterBytesFile, f"_{attrName}", goodValue)
            assert self.failedUnregisterBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUnregisterBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUnregisterBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUnregisterBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnregisterBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedUnregisterBytesFile.to_dict()
        checksum = self.failedUnregisterBytesFile.checksum

        assert self.failedUnregisterBytesFile.update("not_a_dict") == False
        assert self.failedUnregisterBytesFile.update({"unknownKey": 1}) == False
        assert self.failedUnregisterBytesFile.from_dict("not_a_dict") == False
        assert self.failedUnregisterBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUnregisterBytesFile.checksum == checksum

        with mock.patch.object(FailedUnregisterFile, "to_dict", return_value=False):
            assert self.failedUnregisterBytesFile.to_dict() == {}
        with mock.patch.object(FailedUnregisterFile, "from_dict", return_value=False):
            assert self.failedUnregisterBytesFile.from_dict(data) == False
        with mock.patch.object(FailedUnregisterFile, "check_attributes_conformity", return_value=False):
            assert self.failedUnregisterBytesFile.check_attributes_conformity() == False

        self.failedUnregisterBytesFile.lock()
        assert self.failedUnregisterBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUnregisterBytesFile.from_dict(data) == False
