"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileValidity import *

class Test_failedCheckBytesLogFileValidity_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileValidity

            attribute:
                failedCheckBytesLogFileValidity: class to test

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
        self.failedCheckBytesLogFileValidity = FailedCheckBytesLogFileValidity(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check bytes log file validity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesLogFileValidity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesLogFileValidity",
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
        assert isinstance(self.failedCheckBytesLogFileValidity, FailedCheckBytesLogFileValidity)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileInformationError)
        assert isinstance(self.failedCheckBytesLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, ClassAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, ClassError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, ClassEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, Error)
        assert isinstance(self.failedCheckBytesLogFileValidity, Event)
        assert isinstance(self.failedCheckBytesLogFileValidity, MainClass)
        assert isinstance(self.failedCheckBytesLogFileValidity, Exception)

        assert self.failedCheckBytesLogFileValidity.id == 1
        assert self.failedCheckBytesLogFileValidity.accessorName == "testAccessor"
        assert self.failedCheckBytesLogFileValidity.accessType == "check"
        assert self.failedCheckBytesLogFileValidity.targetId == 42
        assert self.failedCheckBytesLogFileValidity.eventType == "bytesLogFileInformationError"
        assert self.failedCheckBytesLogFileValidity.event == "failed check bytes log file validity"
        assert self.failedCheckBytesLogFileValidity.eventCode == 500
        assert self.failedCheckBytesLogFileValidity.classType == "FailedCheckBytesLogFileValidity"
        assert self.failedCheckBytesLogFileValidity.className == "FailedCheckBytesLogFileValidity"
        assert self.failedCheckBytesLogFileValidity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesLogFileValidity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileInformationError"
        assert defaultErr.event == "failed check bytes log file validity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesLogFileValidity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesLogFileValidity):
            raise defaultErr
        with self.assertRaises(BytesLogFileInformationError):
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
            FailedCheckBytesLogFileValidity(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesLogFileValidity.to_dict()
        createdError = FailedCheckBytesLogFileValidity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesLogFileValidity)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileValidity.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesLogFileValidity.to_json()
        createdError = FailedCheckBytesLogFileValidity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesLogFileValidity)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileValidity.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesLogFileValidity.to_bytes()
        createdError = FailedCheckBytesLogFileValidity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesLogFileValidity)
        assert isinstance(createdError, BytesLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileValidity.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesLogFileValidity.set_target_from_file, self.failedCheckBytesLogFileValidity.set_target_from_instance):
            self.failedCheckBytesLogFileValidity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileValidity.targetId == 55
            assert self.failedCheckBytesLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileValidity.targetClassName == "CustomFile"
            assert self.failedCheckBytesLogFileValidity.targetClassId == 12
            assert self.failedCheckBytesLogFileValidity.targetClassCode == 0x120
            assert self.failedCheckBytesLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileValidity.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesLogFileValidity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesLogFileValidity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesLogFileValidity.targetId == 55
            assert self.failedCheckBytesLogFileValidity.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesLogFileValidity.lock()
        assert self.failedCheckBytesLogFileValidity.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesLogFileValidity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesLogFileValidity.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesLogFileValidity.update({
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
        assert self.failedCheckBytesLogFileValidity.targetFilePath == "data/updated.log"
        assert self.failedCheckBytesLogFileValidity.targetFileName == "updated.log"
        assert self.failedCheckBytesLogFileValidity.targetFileSize == 88
        assert self.failedCheckBytesLogFileValidity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesLogFileValidity.targetId == 43
        assert self.failedCheckBytesLogFileValidity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesLogFileValidity(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check bytes log file validity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check bytes log file validity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes log file validity error_identity",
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
                FailedCheckBytesLogFileValidity.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesLogFileValidity.__init_from_json__(instance.to_json()),
                FailedCheckBytesLogFileValidity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesLogFileValidity, FileEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, FileError)
        assert isinstance(self.failedCheckBytesLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, FileInformationError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesFileEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesFileError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesFileInformationError)
        assert isinstance(self.failedCheckBytesLogFileValidity, LogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, LogFileError)
        assert isinstance(self.failedCheckBytesLogFileValidity, LogFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, LogFileInformationError)
        assert isinstance(self.failedCheckBytesLogFileValidity, FailedCheckLogFileValidity)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileValidity, BytesLogFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileValidity.set_target_from_file, self.failedCheckBytesLogFileValidity.set_target_from_instance):
            self.failedCheckBytesLogFileValidity.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileValidity.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesLogFileValidity.targetBytesFormat == "png"
            assert self.failedCheckBytesLogFileValidity.targetBytesIsBinary == True

            checksum = self.failedCheckBytesLogFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileValidity.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesLogFileValidity()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesLogFileValidity, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileValidity, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileValidity, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileValidity, attrName)
            assert getattr(self.failedCheckBytesLogFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileValidity.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileValidity.to_dict() == {}
            assert str(self.failedCheckBytesLogFileValidity) == "class not conform"

            setattr(self.failedCheckBytesLogFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileValidity.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesLogFileValidity.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesLogFileValidity.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileValidity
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

        for setTarget in (self.failedCheckBytesLogFileValidity.set_target_from_file, self.failedCheckBytesLogFileValidity.set_target_from_instance):
            self.failedCheckBytesLogFileValidity.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileValidity.targetLogIsValid == True
            assert self.failedCheckBytesLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileValidity.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckBytesLogFileValidity.targetLogIsValid == False
            assert self.failedCheckBytesLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileValidity.targetLogDamagedLineCount == 1

            checksum = self.failedCheckBytesLogFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileValidity.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckBytesLogFileValidity()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileValidity(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckBytesLogFileValidity, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileValidity, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileValidity, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileValidity, attrName)
            assert getattr(self.failedCheckBytesLogFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileValidity.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileValidity.to_dict() == {}
            assert str(self.failedCheckBytesLogFileValidity) == "class not conform"

            setattr(self.failedCheckBytesLogFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileValidity.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckBytesLogFileValidity.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckBytesLogFileValidity.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckBytesLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileValidity
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckBytesLogFileValidity.to_dict()
        checksum = self.failedCheckBytesLogFileValidity.checksum

        assert self.failedCheckBytesLogFileValidity.update("not_a_dict") == False
        assert self.failedCheckBytesLogFileValidity.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesLogFileValidity.from_dict("not_a_dict") == False
        assert self.failedCheckBytesLogFileValidity.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileValidity.checksum == checksum

        with mock.patch.object(FailedCheckLogFileValidity, "to_dict", return_value=False):
            assert self.failedCheckBytesLogFileValidity.to_dict() == {}
        with mock.patch.object(FailedCheckLogFileValidity, "from_dict", return_value=False):
            assert self.failedCheckBytesLogFileValidity.from_dict(data) == False
        with mock.patch.object(FailedCheckLogFileValidity, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesLogFileValidity.check_attributes_conformity() == False

        self.failedCheckBytesLogFileValidity.lock()
        assert self.failedCheckBytesLogFileValidity.update({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileValidity.from_dict(data) == False