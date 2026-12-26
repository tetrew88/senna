"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileModificationDatetime import *

class Test_failedGetBytesLogFileModificationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileModificationDatetime

            attribute:
                failedGetBytesLogFileModificationDatetime: class to test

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
        self.failedGetBytesLogFileModificationDatetime = FailedGetBytesLogFileModificationDatetime(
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
            event="failed get bytes log file modification datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesLogFileModificationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesLogFileModificationDatetime",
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
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FailedGetBytesLogFileModificationDatetime)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, ClassAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, ClassError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, ClassEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, Error)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, Event)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, MainClass)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, Exception)

        assert self.failedGetBytesLogFileModificationDatetime.id == 1
        assert self.failedGetBytesLogFileModificationDatetime.accessorName == "testAccessor"
        assert self.failedGetBytesLogFileModificationDatetime.accessType == "get"
        assert self.failedGetBytesLogFileModificationDatetime.targetId == 42
        assert self.failedGetBytesLogFileModificationDatetime.eventType == "bytesLogFileInformationError"
        assert self.failedGetBytesLogFileModificationDatetime.event == "failed get bytes log file modification datetime"
        assert self.failedGetBytesLogFileModificationDatetime.eventCode == 500
        assert self.failedGetBytesLogFileModificationDatetime.classType == "FailedGetBytesLogFileModificationDatetime"
        assert self.failedGetBytesLogFileModificationDatetime.className == "FailedGetBytesLogFileModificationDatetime"
        assert self.failedGetBytesLogFileModificationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesLogFileModificationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileInformationError"
        assert defaultErr.event == "failed get bytes log file modification datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesLogFileModificationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesLogFileModificationDatetime):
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
            FailedGetBytesLogFileModificationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesLogFileModificationDatetime.to_dict()
        createdError = FailedGetBytesLogFileModificationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesLogFileModificationDatetime)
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
            FailedGetBytesLogFileModificationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFileModificationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesLogFileModificationDatetime.to_json()
        createdError = FailedGetBytesLogFileModificationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFileModificationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesLogFileModificationDatetime.to_bytes()
        createdError = FailedGetBytesLogFileModificationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesLogFileModificationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesLogFileModificationDatetime.set_target_from_file, self.failedGetBytesLogFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesLogFileModificationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFileModificationDatetime.targetId == 55
            assert self.failedGetBytesLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFileModificationDatetime.targetClassName == "CustomFile"
            assert self.failedGetBytesLogFileModificationDatetime.targetClassId == 12
            assert self.failedGetBytesLogFileModificationDatetime.targetClassCode == 0x120
            assert self.failedGetBytesLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFileModificationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetBytesLogFileModificationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesLogFileModificationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesLogFileModificationDatetime.targetId == 55
            assert self.failedGetBytesLogFileModificationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetBytesLogFileModificationDatetime.lock()
        assert self.failedGetBytesLogFileModificationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesLogFileModificationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesLogFileModificationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesLogFileModificationDatetime.update({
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
        assert self.failedGetBytesLogFileModificationDatetime.targetFilePath == "data/updated.log"
        assert self.failedGetBytesLogFileModificationDatetime.targetFileName == "updated.log"
        assert self.failedGetBytesLogFileModificationDatetime.targetFileSize == 88
        assert self.failedGetBytesLogFileModificationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesLogFileModificationDatetime.targetId == 43
        assert self.failedGetBytesLogFileModificationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesLogFileModificationDatetime(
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
            event="failed get bytes log file modification datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileModificationDatetime_identity",
            description="instance of failed get bytes log file modification datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileModificationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes log file modification datetime error_identity",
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
                FailedGetBytesLogFileModificationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetBytesLogFileModificationDatetime.__init_from_json__(instance.to_json()),
                FailedGetBytesLogFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FailedGetFileModificationDatetime)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesFileEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesFileError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesFileAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesFileInformationError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FailedGetBytesFileModificationDatetime)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, LogFileEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, LogFileError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, LogFileAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, LogFileInformationError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, FailedGetLogFileModificationDatetime)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileEvent)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileAccessError)
        assert isinstance(self.failedGetBytesLogFileModificationDatetime, BytesLogFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesLogFileModificationDatetime.set_target_from_file, self.failedGetBytesLogFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesLogFileModificationDatetime.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFileModificationDatetime.targetBytesIsAnalyzed == True
            assert self.failedGetBytesLogFileModificationDatetime.targetBytesFormat == "png"
            assert self.failedGetBytesLogFileModificationDatetime.targetBytesIsBinary == True

            checksum = self.failedGetBytesLogFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesLogFileModificationDatetime.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesLogFileModificationDatetime()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesLogFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesLogFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesLogFileModificationDatetime, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesLogFileModificationDatetime, attrName)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesLogFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesLogFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesLogFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetBytesLogFileModificationDatetime) == "class not conform"

            setattr(self.failedGetBytesLogFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesLogFileModificationDatetime.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesLogFileModificationDatetime.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesLogFileModificationDatetime.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesLogFileModificationDatetime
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

        for setTarget in (self.failedGetBytesLogFileModificationDatetime.set_target_from_file, self.failedGetBytesLogFileModificationDatetime.set_target_from_instance):
            self.failedGetBytesLogFileModificationDatetime.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesLogFileModificationDatetime.targetLogIsValid == True
            assert self.failedGetBytesLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetBytesLogFileModificationDatetime.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetBytesLogFileModificationDatetime.targetLogIsValid == False
            assert self.failedGetBytesLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetBytesLogFileModificationDatetime.targetLogDamagedLineCount == 1

            checksum = self.failedGetBytesLogFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesLogFileModificationDatetime.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetBytesLogFileModificationDatetime()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetBytesLogFileModificationDatetime(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetBytesLogFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesLogFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetBytesLogFileModificationDatetime, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetBytesLogFileModificationDatetime, attrName)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesLogFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesLogFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesLogFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetBytesLogFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetBytesLogFileModificationDatetime) == "class not conform"

            setattr(self.failedGetBytesLogFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetBytesLogFileModificationDatetime.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetBytesLogFileModificationDatetime.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetBytesLogFileModificationDatetime.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetBytesLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesLogFileModificationDatetime
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetBytesLogFileModificationDatetime.to_dict()
        checksum = self.failedGetBytesLogFileModificationDatetime.checksum

        assert self.failedGetBytesLogFileModificationDatetime.update("not_a_dict") == False
        assert self.failedGetBytesLogFileModificationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetBytesLogFileModificationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetBytesLogFileModificationDatetime.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetBytesLogFileModificationDatetime.checksum == checksum

        with mock.patch.object(FailedGetBytesFileModificationDatetime, "to_dict", return_value=False):
            assert self.failedGetBytesLogFileModificationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileModificationDatetime, "from_dict", return_value=False):
            assert self.failedGetBytesLogFileModificationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileModificationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesLogFileModificationDatetime.check_attributes_conformity() == False

        self.failedGetBytesLogFileModificationDatetime.lock()
        assert self.failedGetBytesLogFileModificationDatetime.update({"targetLogIsValid": False}) == False
        assert self.failedGetBytesLogFileModificationDatetime.from_dict(data) == False