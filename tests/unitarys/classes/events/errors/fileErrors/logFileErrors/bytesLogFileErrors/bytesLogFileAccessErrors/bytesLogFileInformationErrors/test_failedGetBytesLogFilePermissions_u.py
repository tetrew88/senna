"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFilePermissions import *

class Test_failedGetBytesLogFilePermissions_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFilePermissions

            attribute:
                failedGetBytesLogFilePermissions: class to test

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
        self.failedGetBytesLogFilePermissions = FailedGetBytesLogFilePermissions(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileInformationError",
            event="failed get bytes log file permissions",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesLogFilePermissions",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesLogFilePermissions",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFilePermissionsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesLogFilePermissions, FailedGetBytesLogFilePermissions)
        assert isinstance(self.failedGetBytesLogFilePermissions, FileInformationError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FileAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, ClassAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, ClassAccessEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, ClassError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, ClassEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, Error)
        assert isinstance(self.failedGetBytesLogFilePermissions, Event)
        assert isinstance(self.failedGetBytesLogFilePermissions, MainClass)
        assert isinstance(self.failedGetBytesLogFilePermissions, Exception)

        assert self.failedGetBytesLogFilePermissions.id == 1
        assert self.failedGetBytesLogFilePermissions.accessorName == "testAccessor"
        assert self.failedGetBytesLogFilePermissions.accessType == "get"
        assert self.failedGetBytesLogFilePermissions.targetId == 42
        assert self.failedGetBytesLogFilePermissions.eventType == "bytesLogFileInformationError"
        assert self.failedGetBytesLogFilePermissions.event == "failed get bytes log file permissions"
        assert self.failedGetBytesLogFilePermissions.eventCode == 500
        assert self.failedGetBytesLogFilePermissions.classType == "FailedGetBytesLogFilePermissions"
        assert self.failedGetBytesLogFilePermissions.className == "FailedGetBytesLogFilePermissions"
        assert self.failedGetBytesLogFilePermissions.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesLogFilePermissions(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileInformationError"
        assert defaultErr.event == "failed get bytes log file permissions"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesLogFilePermissions"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesLogFilePermissions):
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
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesLogFilePermissions.to_dict()
        createdError = FailedGetBytesLogFilePermissions.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesLogFilePermissions)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFilePermissions.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesLogFilePermissions.to_json()
        createdError = FailedGetBytesLogFilePermissions.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesLogFilePermissions)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFilePermissions.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesLogFilePermissions.to_bytes()
        createdError = FailedGetBytesLogFilePermissions.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesLogFilePermissions)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFilePermissions.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedGetBytesLogFilePermissions.set_target_from_file, self.failedGetBytesLogFilePermissions.set_target_from_instance):
            self.failedGetBytesLogFilePermissions.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFilePermissions.targetId == 55
            assert self.failedGetBytesLogFilePermissions.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFilePermissions.targetClassName == "CustomFile"
            assert self.failedGetBytesLogFilePermissions.targetClassId == 12
            assert self.failedGetBytesLogFilePermissions.targetClassCode == 0x120
            assert self.failedGetBytesLogFilePermissions.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFilePermissions.targetFileName == sourceFile.fileName
            assert self.failedGetBytesLogFilePermissions.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesLogFilePermissions.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesLogFilePermissions.targetId == 55
            assert self.failedGetBytesLogFilePermissions.targetFileSize == sourceFile.fileSize

        self.failedGetBytesLogFilePermissions.lock()
        assert self.failedGetBytesLogFilePermissions.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesLogFilePermissions.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesLogFilePermissions.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesLogFilePermissions(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesLogFilePermissions.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetBytesLogFilePermissions.targetFilePath == "data/updated.log"
        assert self.failedGetBytesLogFilePermissions.targetFileName == "updated.log"
        assert self.failedGetBytesLogFilePermissions.targetFileSize == 88
        assert self.failedGetBytesLogFilePermissions.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesLogFilePermissions.targetId == 43
        assert self.failedGetBytesLogFilePermissions.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesLogFilePermissions(
            accessorName="_identity",
            accessType="get_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="failed get bytes log file permissions_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFilePermissions_identity",
            description="instance of failed get bytes log file permissions error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFilePermissions_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes log file permissions error_identity",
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
                FailedGetBytesLogFilePermissions.__init_from_dict__(instance.to_dict()),
                FailedGetBytesLogFilePermissions.__init_from_json__(instance.to_json()),
                FailedGetBytesLogFilePermissions.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesLogFilePermissions, FileEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, FileError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FileAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FileInformationError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FailedGetFilePermissions)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesFileEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesFileError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesFileAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesFileInformationError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FailedGetBytesFilePermissions)
        assert isinstance(self.failedGetBytesLogFilePermissions, LogFileEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, LogFileError)
        assert isinstance(self.failedGetBytesLogFilePermissions, LogFileAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, LogFileInformationError)
        assert isinstance(self.failedGetBytesLogFilePermissions, FailedGetLogFilePermissions)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileEvent)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileAccessError)
        assert isinstance(self.failedGetBytesLogFilePermissions, BytesLogFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesLogFilePermissions.set_target_from_file, self.failedGetBytesLogFilePermissions.set_target_from_instance):
            self.failedGetBytesLogFilePermissions.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFilePermissions.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFilePermissions.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFilePermissions.targetBytesIsAnalyzed == True
            assert self.failedGetBytesLogFilePermissions.targetBytesFormat == "png"
            assert self.failedGetBytesLogFilePermissions.targetBytesIsBinary == True

            checksum = self.failedGetBytesLogFilePermissions.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesLogFilePermissions.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesLogFilePermissions()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesLogFilePermissions, attrName, newValue)
            assert getattr(self.failedGetBytesLogFilePermissions, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesLogFilePermissions, attrName, badValue)

            assert getattr(self.failedGetBytesLogFilePermissions, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesLogFilePermissions, attrName)
            assert getattr(self.failedGetBytesLogFilePermissions, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesLogFilePermissions, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesLogFilePermissions, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesLogFilePermissions.check_attributes_conformity() == False
            assert self.failedGetBytesLogFilePermissions.to_dict() == {}
            assert str(self.failedGetBytesLogFilePermissions) == "class not conform"

            setattr(self.failedGetBytesLogFilePermissions, f"_{attrName}", goodValue)
            assert self.failedGetBytesLogFilePermissions.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesLogFilePermissions.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesLogFilePermissions.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesLogFilePermissions(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesLogFilePermissions
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedGetBytesLogFilePermissions.set_target_from_file, self.failedGetBytesLogFilePermissions.set_target_from_instance):
            self.failedGetBytesLogFilePermissions.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFilePermissions.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFilePermissions.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFilePermissions.targetLogIsValid == True
            assert self.failedGetBytesLogFilePermissions.targetLogEntryCount == 2
            assert self.failedGetBytesLogFilePermissions.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetBytesLogFilePermissions.targetLogIsValid == False
            assert self.failedGetBytesLogFilePermissions.targetLogEntryCount == 2
            assert self.failedGetBytesLogFilePermissions.targetLogDamagedLineCount == 1

            checksum = self.failedGetBytesLogFilePermissions.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesLogFilePermissions.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetBytesLogFilePermissions()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFilePermissions(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetBytesLogFilePermissions, attrName, newValue)
            assert getattr(self.failedGetBytesLogFilePermissions, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesLogFilePermissions, attrName, badValue)

            assert getattr(self.failedGetBytesLogFilePermissions, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetBytesLogFilePermissions, attrName)
            assert getattr(self.failedGetBytesLogFilePermissions, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesLogFilePermissions, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesLogFilePermissions, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesLogFilePermissions.check_attributes_conformity() == False
            assert self.failedGetBytesLogFilePermissions.to_dict() == {}
            assert str(self.failedGetBytesLogFilePermissions) == "class not conform"

            setattr(self.failedGetBytesLogFilePermissions, f"_{attrName}", goodValue)
            assert self.failedGetBytesLogFilePermissions.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetBytesLogFilePermissions.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetBytesLogFilePermissions.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetBytesLogFilePermissions(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesLogFilePermissions
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetBytesLogFilePermissions.to_dict()
        checksum = self.failedGetBytesLogFilePermissions.checksum

        assert self.failedGetBytesLogFilePermissions.update("not_a_dict") == False
        assert self.failedGetBytesLogFilePermissions.update({"unknownKey": 1}) == False
        assert self.failedGetBytesLogFilePermissions.from_dict("not_a_dict") == False
        assert self.failedGetBytesLogFilePermissions.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetBytesLogFilePermissions.checksum == checksum

        with mock.patch.object(FailedGetBytesFilePermissions, "to_dict", return_value=False):
            assert self.failedGetBytesLogFilePermissions.to_dict() == {}
        with mock.patch.object(FailedGetBytesFilePermissions, "from_dict", return_value=False):
            assert self.failedGetBytesLogFilePermissions.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFilePermissions, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesLogFilePermissions.check_attributes_conformity() == False

        self.failedGetBytesLogFilePermissions.lock()
        assert self.failedGetBytesLogFilePermissions.update({"targetLogIsValid": False}) == False
        assert self.failedGetBytesLogFilePermissions.from_dict(data) == False