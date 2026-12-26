"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileInactiveError import *

class Test_bytesLogFileInactiveError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileInactiveError

            attribute:
                bytesLogFileInactiveError: class to test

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
        self.bytesLogFileInactiveError = BytesLogFileInactiveError(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="bytesLogFileStateError",
            event="bytes log file inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileInactiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInactiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileInactiveError)
        assert isinstance(self.bytesLogFileInactiveError, FileStateError)
        assert isinstance(self.bytesLogFileInactiveError, ClassStateError)
        assert isinstance(self.bytesLogFileInactiveError, ClassStateEvent)
        assert isinstance(self.bytesLogFileInactiveError, ClassError)
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileError)
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInactiveError, ClassEvent)
        assert isinstance(self.bytesLogFileInactiveError, Error)
        assert isinstance(self.bytesLogFileInactiveError, Event)
        assert isinstance(self.bytesLogFileInactiveError, MainClass)
        assert isinstance(self.bytesLogFileInactiveError, Exception)

        assert self.bytesLogFileInactiveError.id == 1
        assert self.bytesLogFileInactiveError.stateName == "isActive"
        assert self.bytesLogFileInactiveError.oldState == "False"
        assert self.bytesLogFileInactiveError.newState == "True"
        assert self.bytesLogFileInactiveError.targetId == 42
        assert self.bytesLogFileInactiveError.eventType == "bytesLogFileStateError"
        assert self.bytesLogFileInactiveError.event == "bytes log file inactive error"
        assert self.bytesLogFileInactiveError.eventCode == 409
        assert self.bytesLogFileInactiveError.classType == "BytesLogFileInactiveError"
        assert self.bytesLogFileInactiveError.className == "BytesLogFileInactiveError"
        assert self.bytesLogFileInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "bytes log file inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileInactiveError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            BytesLogFileInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileInactiveError.to_dict()
        createdError = BytesLogFileInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileInactiveError.to_json()
        createdError = BytesLogFileInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileInactiveError.to_bytes()
        createdError = BytesLogFileInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileInactiveError.set_target_from_file, self.bytesLogFileInactiveError.set_target_from_instance):
            self.bytesLogFileInactiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInactiveError.targetId == 55
            assert self.bytesLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInactiveError.targetClassName == "CustomFile"
            assert self.bytesLogFileInactiveError.targetClassId == 12
            assert self.bytesLogFileInactiveError.targetClassCode == 0x120
            assert self.bytesLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInactiveError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileInactiveError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileInactiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileInactiveError.targetId == 55
            assert self.bytesLogFileInactiveError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileInactiveError.lock()
        assert self.bytesLogFileInactiveError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileInactiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileInactiveError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileInactiveError.update({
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
        assert self.bytesLogFileInactiveError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileInactiveError.targetFileName == "updated.log"
        assert self.bytesLogFileInactiveError.targetFileSize == 88
        assert self.bytesLogFileInactiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileInactiveError.targetId == 43
        assert self.bytesLogFileInactiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileInactiveError(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="bytes log file inactive error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInactiveError_identity",
            description="instance of bytes log file inactive error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInactiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file inactive error_identity",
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
                BytesLogFileInactiveError.__init_from_dict__(instance.to_dict()),
                BytesLogFileInactiveError.__init_from_json__(instance.to_json()),
                BytesLogFileInactiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileInactiveError, FileEvent)
        assert isinstance(self.bytesLogFileInactiveError, FileError)
        assert isinstance(self.bytesLogFileInactiveError, FileStateError)
        assert isinstance(self.bytesLogFileInactiveError, FileInactiveError)
        assert isinstance(self.bytesLogFileInactiveError, BytesFileEvent)
        assert isinstance(self.bytesLogFileInactiveError, BytesFileError)
        assert isinstance(self.bytesLogFileInactiveError, BytesFileStateError)
        assert isinstance(self.bytesLogFileInactiveError, BytesFileInactiveError)
        assert isinstance(self.bytesLogFileInactiveError, LogFileEvent)
        assert isinstance(self.bytesLogFileInactiveError, LogFileError)
        assert isinstance(self.bytesLogFileInactiveError, LogFileStateError)
        assert isinstance(self.bytesLogFileInactiveError, LogFileInactiveError)
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileError)
        assert isinstance(self.bytesLogFileInactiveError, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileInactiveError.set_target_from_file, self.bytesLogFileInactiveError.set_target_from_instance):
            self.bytesLogFileInactiveError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInactiveError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileInactiveError.targetBytesFormat == "png"
            assert self.bytesLogFileInactiveError.targetBytesIsBinary == True

            checksum = self.bytesLogFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInactiveError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileInactiveError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileInactiveError, attrName, newValue)
            assert getattr(self.bytesLogFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInactiveError, attrName, badValue)

            assert getattr(self.bytesLogFileInactiveError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileInactiveError, attrName)
            assert getattr(self.bytesLogFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInactiveError.check_attributes_conformity() == False
            assert self.bytesLogFileInactiveError.to_dict() == {}
            assert str(self.bytesLogFileInactiveError) == "class not conform"

            setattr(self.bytesLogFileInactiveError, f"_{attrName}", goodValue)
            assert self.bytesLogFileInactiveError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileInactiveError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileInactiveError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInactiveError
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

        for setTarget in (self.bytesLogFileInactiveError.set_target_from_file, self.bytesLogFileInactiveError.set_target_from_instance):
            self.bytesLogFileInactiveError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInactiveError.targetLogIsValid == True
            assert self.bytesLogFileInactiveError.targetLogEntryCount == 2
            assert self.bytesLogFileInactiveError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileInactiveError.targetLogIsValid == False
            assert self.bytesLogFileInactiveError.targetLogEntryCount == 2
            assert self.bytesLogFileInactiveError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInactiveError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileInactiveError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileInactiveError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileInactiveError, attrName, newValue)
            assert getattr(self.bytesLogFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInactiveError, attrName, badValue)

            assert getattr(self.bytesLogFileInactiveError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileInactiveError, attrName)
            assert getattr(self.bytesLogFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInactiveError.check_attributes_conformity() == False
            assert self.bytesLogFileInactiveError.to_dict() == {}
            assert str(self.bytesLogFileInactiveError) == "class not conform"

            setattr(self.bytesLogFileInactiveError, f"_{attrName}", goodValue)
            assert self.bytesLogFileInactiveError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileInactiveError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileInactiveError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInactiveError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileInactiveError.to_dict()
        checksum = self.bytesLogFileInactiveError.checksum

        assert self.bytesLogFileInactiveError.update("not_a_dict") == False
        assert self.bytesLogFileInactiveError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileInactiveError.from_dict("not_a_dict") == False
        assert self.bytesLogFileInactiveError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInactiveError.checksum == checksum

        with mock.patch.object(BytesFileInactiveError, "to_dict", return_value=False):
            assert self.bytesLogFileInactiveError.to_dict() == {}
        with mock.patch.object(BytesFileInactiveError, "from_dict", return_value=False):
            assert self.bytesLogFileInactiveError.from_dict(data) == False
        with mock.patch.object(BytesFileInactiveError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileInactiveError.check_attributes_conformity() == False

        self.bytesLogFileInactiveError.lock()
        assert self.bytesLogFileInactiveError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInactiveError.from_dict(data) == False