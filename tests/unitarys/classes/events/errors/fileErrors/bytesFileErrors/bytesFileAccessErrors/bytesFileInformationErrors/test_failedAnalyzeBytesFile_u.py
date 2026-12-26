"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedAnalyzeBytesFile import *

class Test_failedAnalyzeBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesFile

            attribute:
                failedAnalyzeBytesFile: class to test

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
        self.failedAnalyzeBytesFile = FailedAnalyzeBytesFile(
            id=1,
            accessorName="testAccessor",
            accessType="analyze",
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
            event="failed analyze bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAnalyzeBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAnalyzeBytesFile",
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
        assert isinstance(self.failedAnalyzeBytesFile, FailedAnalyzeBytesFile)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileInformationError)
        assert isinstance(self.failedAnalyzeBytesFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesFile, ClassAccessError)
        assert isinstance(self.failedAnalyzeBytesFile, ClassAccessEvent)
        assert isinstance(self.failedAnalyzeBytesFile, ClassError)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileError)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileEvent)
        assert isinstance(self.failedAnalyzeBytesFile, ClassEvent)
        assert isinstance(self.failedAnalyzeBytesFile, Error)
        assert isinstance(self.failedAnalyzeBytesFile, Event)
        assert isinstance(self.failedAnalyzeBytesFile, MainClass)
        assert isinstance(self.failedAnalyzeBytesFile, Exception)

        assert self.failedAnalyzeBytesFile.id == 1
        assert self.failedAnalyzeBytesFile.accessorName == "testAccessor"
        assert self.failedAnalyzeBytesFile.accessType == "analyze"
        assert self.failedAnalyzeBytesFile.targetId == 42
        assert self.failedAnalyzeBytesFile.eventType == "bytesFileInformationError"
        assert self.failedAnalyzeBytesFile.event == "failed analyze bytes file"
        assert self.failedAnalyzeBytesFile.eventCode == 500
        assert self.failedAnalyzeBytesFile.classType == "FailedAnalyzeBytesFile"
        assert self.failedAnalyzeBytesFile.className == "FailedAnalyzeBytesFile"
        assert self.failedAnalyzeBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAnalyzeBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "analyze"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileInformationError"
        assert defaultErr.event == "failed analyze bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAnalyzeBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAnalyzeBytesFile):
            raise defaultErr
        with self.assertRaises(BytesFileInformationError):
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
            FailedAnalyzeBytesFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAnalyzeBytesFile.to_dict()
        createdError = FailedAnalyzeBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAnalyzeBytesFile)
        assert isinstance(createdError, BytesFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "analyze"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesFile.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAnalyzeBytesFile.to_json()
        createdError = FailedAnalyzeBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAnalyzeBytesFile)
        assert isinstance(createdError, BytesFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesFile.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAnalyzeBytesFile.to_bytes()
        createdError = FailedAnalyzeBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAnalyzeBytesFile)
        assert isinstance(createdError, BytesFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesFile.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAnalyzeBytesFile.set_target_from_file, self.failedAnalyzeBytesFile.set_target_from_instance):
            self.failedAnalyzeBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesFile.targetId == 55
            assert self.failedAnalyzeBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesFile.targetClassName == "CustomFile"
            assert self.failedAnalyzeBytesFile.targetClassId == 12
            assert self.failedAnalyzeBytesFile.targetClassCode == 0x120
            assert self.failedAnalyzeBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesFile.targetFileName == sourceFile.fileName
            assert self.failedAnalyzeBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedAnalyzeBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAnalyzeBytesFile.targetId == 55
            assert self.failedAnalyzeBytesFile.targetFileSize == sourceFile.fileSize

        self.failedAnalyzeBytesFile.lock()
        assert self.failedAnalyzeBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedAnalyzeBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAnalyzeBytesFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAnalyzeBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAnalyzeBytesFile.update({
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
        assert self.failedAnalyzeBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedAnalyzeBytesFile.targetFileName == "updated.bin"
        assert self.failedAnalyzeBytesFile.targetFileSize == 88
        assert self.failedAnalyzeBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAnalyzeBytesFile.targetId == 43
        assert self.failedAnalyzeBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAnalyzeBytesFile(
            accessorName="_identity",
            accessType="analyze_identity",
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
            event="failed analyze bytes file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed analyze bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed analyze bytes file error_identity",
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
                FailedAnalyzeBytesFile.__init_from_dict__(instance.to_dict()),
                FailedAnalyzeBytesFile.__init_from_json__(instance.to_json()),
                FailedAnalyzeBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAnalyzeBytesFile, FileEvent)
        assert isinstance(self.failedAnalyzeBytesFile, FileError)
        assert isinstance(self.failedAnalyzeBytesFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesFile, FileInformationError)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileEvent)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileError)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileAccessError)
        assert isinstance(self.failedAnalyzeBytesFile, BytesFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedAnalyzeBytesFile.set_target_from_file, self.failedAnalyzeBytesFile.set_target_from_instance):
            self.failedAnalyzeBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesFile.targetBytesIsAnalyzed == True
            assert self.failedAnalyzeBytesFile.targetBytesFormat == "png"
            assert self.failedAnalyzeBytesFile.targetBytesIsBinary == True

            checksum = self.failedAnalyzeBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedAnalyzeBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedAnalyzeBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedAnalyzeBytesFile, attrName, newValue)
            assert getattr(self.failedAnalyzeBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAnalyzeBytesFile, attrName, badValue)

            assert getattr(self.failedAnalyzeBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAnalyzeBytesFile, attrName)
            assert getattr(self.failedAnalyzeBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedAnalyzeBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedAnalyzeBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedAnalyzeBytesFile.check_attributes_conformity() == False
            assert self.failedAnalyzeBytesFile.to_dict() == {}
            assert str(self.failedAnalyzeBytesFile) == "class not conform"

            setattr(self.failedAnalyzeBytesFile, f"_{attrName}", goodValue)
            assert self.failedAnalyzeBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedAnalyzeBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedAnalyzeBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedAnalyzeBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAnalyzeBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)
