"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileSize import *

class Test_failedGetBytesFileSize_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesFileSize

            attribute:
                failedGetBytesFileSize: class to test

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
        self.failedGetBytesFileSize = FailedGetBytesFileSize(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="bytesFileInformationError",
            event="failed get bytes file size",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesFileSize",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesFileSize",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileSizeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesFileSize, FailedGetBytesFileSize)
        assert isinstance(self.failedGetBytesFileSize, FileInformationError)
        assert isinstance(self.failedGetBytesFileSize, FileAccessError)
        assert isinstance(self.failedGetBytesFileSize, ClassAccessError)
        assert isinstance(self.failedGetBytesFileSize, ClassAccessEvent)
        assert isinstance(self.failedGetBytesFileSize, ClassError)
        assert isinstance(self.failedGetBytesFileSize, BytesFileError)
        assert isinstance(self.failedGetBytesFileSize, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileSize, ClassEvent)
        assert isinstance(self.failedGetBytesFileSize, Error)
        assert isinstance(self.failedGetBytesFileSize, Event)
        assert isinstance(self.failedGetBytesFileSize, MainClass)
        assert isinstance(self.failedGetBytesFileSize, Exception)

        assert self.failedGetBytesFileSize.id == 1
        assert self.failedGetBytesFileSize.accessorName == "testAccessor"
        assert self.failedGetBytesFileSize.accessType == "get"
        assert self.failedGetBytesFileSize.targetId == 42
        assert self.failedGetBytesFileSize.eventType == "bytesFileInformationError"
        assert self.failedGetBytesFileSize.event == "failed get bytes file size"
        assert self.failedGetBytesFileSize.eventCode == 500
        assert self.failedGetBytesFileSize.classType == "FailedGetBytesFileSize"
        assert self.failedGetBytesFileSize.className == "FailedGetBytesFileSize"
        assert self.failedGetBytesFileSize.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesFileSize(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed get bytes file size"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesFileSize"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesFileSize):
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
            FailedGetBytesFileSize(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileSize(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileSize(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesFileSize.to_dict()
        createdError = FailedGetBytesFileSize.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileSize.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileSize.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesFileSize.to_json()
        createdError = FailedGetBytesFileSize.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileSize.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileSize.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesFileSize.to_bytes()
        createdError = FailedGetBytesFileSize.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileSize.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileSize.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesFileSize.set_target_from_file, self.failedGetBytesFileSize.set_target_from_instance):
            self.failedGetBytesFileSize.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileSize.targetId == 55
            assert self.failedGetBytesFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileSize.targetClassName == "CustomFile"
            assert self.failedGetBytesFileSize.targetClassId == 12
            assert self.failedGetBytesFileSize.targetClassCode == 0x120
            assert self.failedGetBytesFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileSize.targetFileName == sourceFile.fileName
            assert self.failedGetBytesFileSize.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesFileSize.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesFileSize.targetId == 55
            assert self.failedGetBytesFileSize.targetFileSize == sourceFile.fileSize

        self.failedGetBytesFileSize.lock()
        assert self.failedGetBytesFileSize.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesFileSize.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesFileSize.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesFileSize.update({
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
        assert self.failedGetBytesFileSize.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesFileSize.targetFileName == "updated.bin"
        assert self.failedGetBytesFileSize.targetFileSize == 88
        assert self.failedGetBytesFileSize.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesFileSize.targetId == 43
        assert self.failedGetBytesFileSize.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesFileSize(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get bytes file size_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileSize_identity",
            description="instance of failed get bytes file size error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileSize_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes file size error_identity",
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
                FailedGetBytesFileSize.__init_from_dict__(instance.to_dict()),
                FailedGetBytesFileSize.__init_from_json__(instance.to_json()),
                FailedGetBytesFileSize.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesFileSize, FileEvent)
        assert isinstance(self.failedGetBytesFileSize, FileError)
        assert isinstance(self.failedGetBytesFileSize, FileAccessError)
        assert isinstance(self.failedGetBytesFileSize, FileInformationError)
        assert isinstance(self.failedGetBytesFileSize, FailedGetFileSize)
        assert isinstance(self.failedGetBytesFileSize, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileSize, BytesFileError)
        assert isinstance(self.failedGetBytesFileSize, BytesFileAccessError)
        assert isinstance(self.failedGetBytesFileSize, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetBytesFileSize.set_target_from_file, self.failedGetBytesFileSize.set_target_from_instance):
            self.failedGetBytesFileSize.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileSize.targetBytesIsAnalyzed == True
            assert self.failedGetBytesFileSize.targetBytesFormat == "png"
            assert self.failedGetBytesFileSize.targetBytesIsBinary == True

            checksum = self.failedGetBytesFileSize.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesFileSize.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesFileSize()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesFileSize(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesFileSize(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileSize(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesFileSize, attrName, newValue)
            assert getattr(self.failedGetBytesFileSize, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesFileSize, attrName, badValue)

            assert getattr(self.failedGetBytesFileSize, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesFileSize, attrName)
            assert getattr(self.failedGetBytesFileSize, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesFileSize, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesFileSize, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesFileSize.check_attributes_conformity() == False
            assert self.failedGetBytesFileSize.to_dict() == {}
            assert str(self.failedGetBytesFileSize) == "class not conform"

            setattr(self.failedGetBytesFileSize, f"_{attrName}", goodValue)
            assert self.failedGetBytesFileSize.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesFileSize.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesFileSize.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesFileSize
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedGetBytesFileSize.to_dict()
        checksum = self.failedGetBytesFileSize.checksum

        assert self.failedGetBytesFileSize.update("not_a_dict") == False
        assert self.failedGetBytesFileSize.update({"unknownKey": 1}) == False
        assert self.failedGetBytesFileSize.from_dict("not_a_dict") == False
        assert self.failedGetBytesFileSize.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileSize.checksum == checksum

        with mock.patch.object(FailedGetFileSize, "to_dict", return_value=False):
            assert self.failedGetBytesFileSize.to_dict() == {}
        with mock.patch.object(FailedGetFileSize, "from_dict", return_value=False):
            assert self.failedGetBytesFileSize.from_dict(data) == False
        with mock.patch.object(FailedGetFileSize, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesFileSize.check_attributes_conformity() == False

        self.failedGetBytesFileSize.lock()
        assert self.failedGetBytesFileSize.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileSize.from_dict(data) == False
