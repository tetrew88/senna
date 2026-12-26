"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileName import *

class Test_failedGetBytesFileName_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesFileName

            attribute:
                failedGetBytesFileName: class to test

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
        self.failedGetBytesFileName = FailedGetBytesFileName(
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
            event="failed get bytes file name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesFileName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesFileName",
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
        assert isinstance(self.failedGetBytesFileName, FailedGetBytesFileName)
        assert isinstance(self.failedGetBytesFileName, FileInformationError)
        assert isinstance(self.failedGetBytesFileName, FileAccessError)
        assert isinstance(self.failedGetBytesFileName, ClassAccessError)
        assert isinstance(self.failedGetBytesFileName, ClassAccessEvent)
        assert isinstance(self.failedGetBytesFileName, ClassError)
        assert isinstance(self.failedGetBytesFileName, BytesFileError)
        assert isinstance(self.failedGetBytesFileName, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileName, ClassEvent)
        assert isinstance(self.failedGetBytesFileName, Error)
        assert isinstance(self.failedGetBytesFileName, Event)
        assert isinstance(self.failedGetBytesFileName, MainClass)
        assert isinstance(self.failedGetBytesFileName, Exception)

        assert self.failedGetBytesFileName.id == 1
        assert self.failedGetBytesFileName.accessorName == "testAccessor"
        assert self.failedGetBytesFileName.accessType == "get"
        assert self.failedGetBytesFileName.targetId == 42
        assert self.failedGetBytesFileName.eventType == "bytesFileInformationError"
        assert self.failedGetBytesFileName.event == "failed get bytes file name"
        assert self.failedGetBytesFileName.eventCode == 500
        assert self.failedGetBytesFileName.classType == "FailedGetBytesFileName"
        assert self.failedGetBytesFileName.className == "FailedGetBytesFileName"
        assert self.failedGetBytesFileName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesFileName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed get bytes file name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesFileName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesFileName):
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
            FailedGetBytesFileName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesFileName.to_dict()
        createdError = FailedGetBytesFileName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesFileName)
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
            FailedGetBytesFileName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesFileName.to_json()
        createdError = FailedGetBytesFileName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesFileName.to_bytes()
        createdError = FailedGetBytesFileName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesFileName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesFileName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesFileName.set_target_from_file, self.failedGetBytesFileName.set_target_from_instance):
            self.failedGetBytesFileName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileName.targetId == 55
            assert self.failedGetBytesFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileName.targetClassName == "CustomFile"
            assert self.failedGetBytesFileName.targetClassId == 12
            assert self.failedGetBytesFileName.targetClassCode == 0x120
            assert self.failedGetBytesFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileName.targetFileName == sourceFile.fileName
            assert self.failedGetBytesFileName.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesFileName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesFileName.targetId == 55
            assert self.failedGetBytesFileName.targetFileSize == sourceFile.fileSize

        self.failedGetBytesFileName.lock()
        assert self.failedGetBytesFileName.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesFileName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesFileName.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesFileName.update({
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
        assert self.failedGetBytesFileName.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesFileName.targetFileName == "updated.bin"
        assert self.failedGetBytesFileName.targetFileSize == 88
        assert self.failedGetBytesFileName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesFileName.targetId == 43
        assert self.failedGetBytesFileName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesFileName(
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
            event="failed get bytes file name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileName_identity",
            description="instance of failed get bytes file name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes file name error_identity",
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
                FailedGetBytesFileName.__init_from_dict__(instance.to_dict()),
                FailedGetBytesFileName.__init_from_json__(instance.to_json()),
                FailedGetBytesFileName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesFileName, FileEvent)
        assert isinstance(self.failedGetBytesFileName, FileError)
        assert isinstance(self.failedGetBytesFileName, FileAccessError)
        assert isinstance(self.failedGetBytesFileName, FileInformationError)
        assert isinstance(self.failedGetBytesFileName, FailedGetFileName)
        assert isinstance(self.failedGetBytesFileName, BytesFileEvent)
        assert isinstance(self.failedGetBytesFileName, BytesFileError)
        assert isinstance(self.failedGetBytesFileName, BytesFileAccessError)
        assert isinstance(self.failedGetBytesFileName, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetBytesFileName.set_target_from_file, self.failedGetBytesFileName.set_target_from_instance):
            self.failedGetBytesFileName.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesFileName.targetBytesIsAnalyzed == True
            assert self.failedGetBytesFileName.targetBytesFormat == "png"
            assert self.failedGetBytesFileName.targetBytesIsBinary == True

            checksum = self.failedGetBytesFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesFileName.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesFileName()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesFileName(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesFileName(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesFileName(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesFileName, attrName, newValue)
            assert getattr(self.failedGetBytesFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesFileName, attrName, badValue)

            assert getattr(self.failedGetBytesFileName, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesFileName, attrName)
            assert getattr(self.failedGetBytesFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesFileName.check_attributes_conformity() == False
            assert self.failedGetBytesFileName.to_dict() == {}
            assert str(self.failedGetBytesFileName) == "class not conform"

            setattr(self.failedGetBytesFileName, f"_{attrName}", goodValue)
            assert self.failedGetBytesFileName.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesFileName.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesFileName.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesFileName
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedGetBytesFileName.to_dict()
        checksum = self.failedGetBytesFileName.checksum

        assert self.failedGetBytesFileName.update("not_a_dict") == False
        assert self.failedGetBytesFileName.update({"unknownKey": 1}) == False
        assert self.failedGetBytesFileName.from_dict("not_a_dict") == False
        assert self.failedGetBytesFileName.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileName.checksum == checksum

        with mock.patch.object(FailedGetFileName, "to_dict", return_value=False):
            assert self.failedGetBytesFileName.to_dict() == {}
        with mock.patch.object(FailedGetFileName, "from_dict", return_value=False):
            assert self.failedGetBytesFileName.from_dict(data) == False
        with mock.patch.object(FailedGetFileName, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesFileName.check_attributes_conformity() == False

        self.failedGetBytesFileName.lock()
        assert self.failedGetBytesFileName.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedGetBytesFileName.from_dict(data) == False
