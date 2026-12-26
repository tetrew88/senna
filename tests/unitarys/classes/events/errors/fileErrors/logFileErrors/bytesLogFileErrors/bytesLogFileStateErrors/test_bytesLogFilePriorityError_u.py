"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFilePriorityError import *

class Test_bytesLogFilePriorityError_u(unittest.TestCase):
    """
        testing class of the BytesLogFilePriorityError

            attribute:
                bytesLogFilePriorityError: class to test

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
        self.bytesLogFilePriorityError = BytesLogFilePriorityError(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="bytes log file priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFilePriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFilePriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFilePriorityError)
        assert isinstance(self.bytesLogFilePriorityError, FileStateError)
        assert isinstance(self.bytesLogFilePriorityError, ClassStateError)
        assert isinstance(self.bytesLogFilePriorityError, ClassStateEvent)
        assert isinstance(self.bytesLogFilePriorityError, ClassError)
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFileError)
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFilePriorityError, ClassEvent)
        assert isinstance(self.bytesLogFilePriorityError, Error)
        assert isinstance(self.bytesLogFilePriorityError, Event)
        assert isinstance(self.bytesLogFilePriorityError, MainClass)
        assert isinstance(self.bytesLogFilePriorityError, Exception)

        assert self.bytesLogFilePriorityError.id == 1
        assert self.bytesLogFilePriorityError.stateName == "priority"
        assert self.bytesLogFilePriorityError.oldState == "1"
        assert self.bytesLogFilePriorityError.newState == "3"
        assert self.bytesLogFilePriorityError.targetId == 42
        assert self.bytesLogFilePriorityError.eventType == "bytesLogFileStateError"
        assert self.bytesLogFilePriorityError.event == "bytes log file priority error"
        assert self.bytesLogFilePriorityError.eventCode == 403
        assert self.bytesLogFilePriorityError.classType == "BytesLogFilePriorityError"
        assert self.bytesLogFilePriorityError.className == "BytesLogFilePriorityError"
        assert self.bytesLogFilePriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFilePriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "bytes log file priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFilePriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFilePriorityError):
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
            BytesLogFilePriorityError(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFilePriorityError.to_dict()
        createdError = BytesLogFilePriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFilePriorityError.to_json()
        createdError = BytesLogFilePriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFilePriorityError.to_bytes()
        createdError = BytesLogFilePriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFilePriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFilePriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFilePriorityError.set_target_from_file, self.bytesLogFilePriorityError.set_target_from_instance):
            self.bytesLogFilePriorityError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityError.targetId == 55
            assert self.bytesLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityError.targetClassName == "CustomFile"
            assert self.bytesLogFilePriorityError.targetClassId == 12
            assert self.bytesLogFilePriorityError.targetClassCode == 0x120
            assert self.bytesLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityError.targetFileName == sourceFile.fileName
            assert self.bytesLogFilePriorityError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFilePriorityError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFilePriorityError.targetId == 55
            assert self.bytesLogFilePriorityError.targetFileSize == sourceFile.fileSize

        self.bytesLogFilePriorityError.lock()
        assert self.bytesLogFilePriorityError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFilePriorityError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFilePriorityError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFilePriorityError.update({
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
        assert self.bytesLogFilePriorityError.targetFilePath == "data/updated.log"
        assert self.bytesLogFilePriorityError.targetFileName == "updated.log"
        assert self.bytesLogFilePriorityError.targetFileSize == 88
        assert self.bytesLogFilePriorityError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFilePriorityError.targetId == 43
        assert self.bytesLogFilePriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFilePriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="bytes log file priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FilePriorityError_identity",
            description="instance of bytes log file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file priority error_identity",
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
                BytesLogFilePriorityError.__init_from_dict__(instance.to_dict()),
                BytesLogFilePriorityError.__init_from_json__(instance.to_json()),
                BytesLogFilePriorityError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFilePriorityError, FileEvent)
        assert isinstance(self.bytesLogFilePriorityError, FileError)
        assert isinstance(self.bytesLogFilePriorityError, FileStateError)
        assert isinstance(self.bytesLogFilePriorityError, FilePriorityError)
        assert isinstance(self.bytesLogFilePriorityError, BytesFileEvent)
        assert isinstance(self.bytesLogFilePriorityError, BytesFileError)
        assert isinstance(self.bytesLogFilePriorityError, BytesFileStateError)
        assert isinstance(self.bytesLogFilePriorityError, BytesFilePriorityError)
        assert isinstance(self.bytesLogFilePriorityError, LogFileEvent)
        assert isinstance(self.bytesLogFilePriorityError, LogFileError)
        assert isinstance(self.bytesLogFilePriorityError, LogFileStateError)
        assert isinstance(self.bytesLogFilePriorityError, LogFilePriorityError)
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFileError)
        assert isinstance(self.bytesLogFilePriorityError, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFilePriorityError.set_target_from_file, self.bytesLogFilePriorityError.set_target_from_instance):
            self.bytesLogFilePriorityError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityError.targetBytesIsAnalyzed == True
            assert self.bytesLogFilePriorityError.targetBytesFormat == "png"
            assert self.bytesLogFilePriorityError.targetBytesIsBinary == True

            checksum = self.bytesLogFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFilePriorityError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFilePriorityError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFilePriorityError, attrName, newValue)
            assert getattr(self.bytesLogFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFilePriorityError, attrName, badValue)

            assert getattr(self.bytesLogFilePriorityError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFilePriorityError, attrName)
            assert getattr(self.bytesLogFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFilePriorityError.check_attributes_conformity() == False
            assert self.bytesLogFilePriorityError.to_dict() == {}
            assert str(self.bytesLogFilePriorityError) == "class not conform"

            setattr(self.bytesLogFilePriorityError, f"_{attrName}", goodValue)
            assert self.bytesLogFilePriorityError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFilePriorityError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFilePriorityError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFilePriorityError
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

        for setTarget in (self.bytesLogFilePriorityError.set_target_from_file, self.bytesLogFilePriorityError.set_target_from_instance):
            self.bytesLogFilePriorityError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFilePriorityError.targetLogIsValid == True
            assert self.bytesLogFilePriorityError.targetLogEntryCount == 2
            assert self.bytesLogFilePriorityError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFilePriorityError.targetLogIsValid == False
            assert self.bytesLogFilePriorityError.targetLogEntryCount == 2
            assert self.bytesLogFilePriorityError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFilePriorityError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFilePriorityError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFilePriorityError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFilePriorityError, attrName, newValue)
            assert getattr(self.bytesLogFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFilePriorityError, attrName, badValue)

            assert getattr(self.bytesLogFilePriorityError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFilePriorityError, attrName)
            assert getattr(self.bytesLogFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFilePriorityError.check_attributes_conformity() == False
            assert self.bytesLogFilePriorityError.to_dict() == {}
            assert str(self.bytesLogFilePriorityError) == "class not conform"

            setattr(self.bytesLogFilePriorityError, f"_{attrName}", goodValue)
            assert self.bytesLogFilePriorityError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFilePriorityError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFilePriorityError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFilePriorityError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFilePriorityError.to_dict()
        checksum = self.bytesLogFilePriorityError.checksum

        assert self.bytesLogFilePriorityError.update("not_a_dict") == False
        assert self.bytesLogFilePriorityError.update({"unknownKey": 1}) == False
        assert self.bytesLogFilePriorityError.from_dict("not_a_dict") == False
        assert self.bytesLogFilePriorityError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFilePriorityError.checksum == checksum

        with mock.patch.object(BytesFilePriorityError, "to_dict", return_value=False):
            assert self.bytesLogFilePriorityError.to_dict() == {}
        with mock.patch.object(BytesFilePriorityError, "from_dict", return_value=False):
            assert self.bytesLogFilePriorityError.from_dict(data) == False
        with mock.patch.object(BytesFilePriorityError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFilePriorityError.check_attributes_conformity() == False

        self.bytesLogFilePriorityError.lock()
        assert self.bytesLogFilePriorityError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFilePriorityError.from_dict(data) == False