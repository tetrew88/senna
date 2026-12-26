"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileReadOnlyError import *

class Test_bytesLogFileReadOnlyError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileReadOnlyError

            attribute:
                bytesLogFileReadOnlyError: class to test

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
        self.bytesLogFileReadOnlyError = BytesLogFileReadOnlyError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="bytes log file read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileReadOnlyError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileReadOnlyError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadOnlyErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileReadOnlyError)
        assert isinstance(self.bytesLogFileReadOnlyError, FileStateError)
        assert isinstance(self.bytesLogFileReadOnlyError, ClassStateError)
        assert isinstance(self.bytesLogFileReadOnlyError, ClassStateEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, ClassError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, ClassEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, Error)
        assert isinstance(self.bytesLogFileReadOnlyError, Event)
        assert isinstance(self.bytesLogFileReadOnlyError, MainClass)
        assert isinstance(self.bytesLogFileReadOnlyError, Exception)

        assert self.bytesLogFileReadOnlyError.id == 1
        assert self.bytesLogFileReadOnlyError.stateName == "readOnly"
        assert self.bytesLogFileReadOnlyError.oldState == "True"
        assert self.bytesLogFileReadOnlyError.newState == "False"
        assert self.bytesLogFileReadOnlyError.targetId == 42
        assert self.bytesLogFileReadOnlyError.eventType == "bytesLogFileStateError"
        assert self.bytesLogFileReadOnlyError.event == "bytes log file read only error"
        assert self.bytesLogFileReadOnlyError.eventCode == 403
        assert self.bytesLogFileReadOnlyError.classType == "BytesLogFileReadOnlyError"
        assert self.bytesLogFileReadOnlyError.className == "BytesLogFileReadOnlyError"
        assert self.bytesLogFileReadOnlyError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileReadOnlyError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "bytes log file read only error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileReadOnlyError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileReadOnlyError):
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
            BytesLogFileReadOnlyError(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileReadOnlyError.to_dict()
        createdError = BytesLogFileReadOnlyError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileReadOnlyError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileReadOnlyError.to_json()
        createdError = BytesLogFileReadOnlyError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileReadOnlyError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileReadOnlyError.to_bytes()
        createdError = BytesLogFileReadOnlyError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileReadOnlyError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileReadOnlyError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileReadOnlyError.set_target_from_file, self.bytesLogFileReadOnlyError.set_target_from_instance):
            self.bytesLogFileReadOnlyError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileReadOnlyError.targetId == 55
            assert self.bytesLogFileReadOnlyError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileReadOnlyError.targetClassName == "CustomFile"
            assert self.bytesLogFileReadOnlyError.targetClassId == 12
            assert self.bytesLogFileReadOnlyError.targetClassCode == 0x120
            assert self.bytesLogFileReadOnlyError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileReadOnlyError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileReadOnlyError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileReadOnlyError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileReadOnlyError.targetId == 55
            assert self.bytesLogFileReadOnlyError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileReadOnlyError.lock()
        assert self.bytesLogFileReadOnlyError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileReadOnlyError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileReadOnlyError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileReadOnlyError.update({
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
        assert self.bytesLogFileReadOnlyError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileReadOnlyError.targetFileName == "updated.log"
        assert self.bytesLogFileReadOnlyError.targetFileSize == 88
        assert self.bytesLogFileReadOnlyError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileReadOnlyError.targetId == 43
        assert self.bytesLogFileReadOnlyError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileReadOnlyError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="bytes log file read only error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileReadOnlyError_identity",
            description="instance of bytes log file read only error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileReadOnlyError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file read only error_identity",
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
                BytesLogFileReadOnlyError.__init_from_dict__(instance.to_dict()),
                BytesLogFileReadOnlyError.__init_from_json__(instance.to_json()),
                BytesLogFileReadOnlyError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileReadOnlyError, FileEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, FileError)
        assert isinstance(self.bytesLogFileReadOnlyError, FileStateError)
        assert isinstance(self.bytesLogFileReadOnlyError, FileReadOnlyError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesFileEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesFileError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesFileStateError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesFileReadOnlyError)
        assert isinstance(self.bytesLogFileReadOnlyError, LogFileEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, LogFileError)
        assert isinstance(self.bytesLogFileReadOnlyError, LogFileStateError)
        assert isinstance(self.bytesLogFileReadOnlyError, LogFileReadOnlyError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileError)
        assert isinstance(self.bytesLogFileReadOnlyError, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileReadOnlyError.set_target_from_file, self.bytesLogFileReadOnlyError.set_target_from_instance):
            self.bytesLogFileReadOnlyError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileReadOnlyError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileReadOnlyError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileReadOnlyError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileReadOnlyError.targetBytesFormat == "png"
            assert self.bytesLogFileReadOnlyError.targetBytesIsBinary == True

            checksum = self.bytesLogFileReadOnlyError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileReadOnlyError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileReadOnlyError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileReadOnlyError, attrName, newValue)
            assert getattr(self.bytesLogFileReadOnlyError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileReadOnlyError, attrName, badValue)

            assert getattr(self.bytesLogFileReadOnlyError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileReadOnlyError, attrName)
            assert getattr(self.bytesLogFileReadOnlyError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileReadOnlyError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileReadOnlyError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileReadOnlyError.check_attributes_conformity() == False
            assert self.bytesLogFileReadOnlyError.to_dict() == {}
            assert str(self.bytesLogFileReadOnlyError) == "class not conform"

            setattr(self.bytesLogFileReadOnlyError, f"_{attrName}", goodValue)
            assert self.bytesLogFileReadOnlyError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileReadOnlyError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileReadOnlyError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileReadOnlyError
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

        for setTarget in (self.bytesLogFileReadOnlyError.set_target_from_file, self.bytesLogFileReadOnlyError.set_target_from_instance):
            self.bytesLogFileReadOnlyError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileReadOnlyError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileReadOnlyError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileReadOnlyError.targetLogIsValid == True
            assert self.bytesLogFileReadOnlyError.targetLogEntryCount == 2
            assert self.bytesLogFileReadOnlyError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileReadOnlyError.targetLogIsValid == False
            assert self.bytesLogFileReadOnlyError.targetLogEntryCount == 2
            assert self.bytesLogFileReadOnlyError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileReadOnlyError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileReadOnlyError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileReadOnlyError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileReadOnlyError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileReadOnlyError, attrName, newValue)
            assert getattr(self.bytesLogFileReadOnlyError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileReadOnlyError, attrName, badValue)

            assert getattr(self.bytesLogFileReadOnlyError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileReadOnlyError, attrName)
            assert getattr(self.bytesLogFileReadOnlyError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileReadOnlyError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileReadOnlyError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileReadOnlyError.check_attributes_conformity() == False
            assert self.bytesLogFileReadOnlyError.to_dict() == {}
            assert str(self.bytesLogFileReadOnlyError) == "class not conform"

            setattr(self.bytesLogFileReadOnlyError, f"_{attrName}", goodValue)
            assert self.bytesLogFileReadOnlyError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileReadOnlyError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileReadOnlyError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileReadOnlyError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileReadOnlyError.to_dict()
        checksum = self.bytesLogFileReadOnlyError.checksum

        assert self.bytesLogFileReadOnlyError.update("not_a_dict") == False
        assert self.bytesLogFileReadOnlyError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileReadOnlyError.from_dict("not_a_dict") == False
        assert self.bytesLogFileReadOnlyError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileReadOnlyError.checksum == checksum

        with mock.patch.object(BytesFileReadOnlyError, "to_dict", return_value=False):
            assert self.bytesLogFileReadOnlyError.to_dict() == {}
        with mock.patch.object(BytesFileReadOnlyError, "from_dict", return_value=False):
            assert self.bytesLogFileReadOnlyError.from_dict(data) == False
        with mock.patch.object(BytesFileReadOnlyError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileReadOnlyError.check_attributes_conformity() == False

        self.bytesLogFileReadOnlyError.lock()
        assert self.bytesLogFileReadOnlyError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileReadOnlyError.from_dict(data) == False