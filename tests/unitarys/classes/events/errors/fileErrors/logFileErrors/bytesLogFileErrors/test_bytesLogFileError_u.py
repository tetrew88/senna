"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileError import *

class Test_bytesLogFileError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileError

            attribute:
                bytesLogFileError: class to test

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
        self.bytesLogFileError = BytesLogFileError(
            id=1,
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
            eventType="bytesLogFileError",
            event="bytes log file error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesLogFileError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileError, BytesLogFileError)
        assert isinstance(self.bytesLogFileError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileError, ClassError)
        assert isinstance(self.bytesLogFileError, ClassEvent)
        assert isinstance(self.bytesLogFileError, Error)
        assert isinstance(self.bytesLogFileError, Event)
        assert isinstance(self.bytesLogFileError, MainClass)
        assert isinstance(self.bytesLogFileError, Exception)

        assert self.bytesLogFileError.id == 1
        assert self.bytesLogFileError.targetId == 42
        assert self.bytesLogFileError.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileError.targetClassName == "TestTargetFile"
        assert self.bytesLogFileError.targetClassId == 10
        assert self.bytesLogFileError.targetClassCode == 0x100
        assert self.bytesLogFileError.eventId == 20
        assert self.bytesLogFileError.eventType == "bytesLogFileError"
        assert self.bytesLogFileError.event == "bytes log file error"
        assert self.bytesLogFileError.eventCode == 500
        assert self.bytesLogFileError.eventLevel == 3
        assert self.bytesLogFileError.classType == "BytesLogFileError"
        assert self.bytesLogFileError.className == "BytesLogFileError"
        assert self.bytesLogFileError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileError"
        assert defaultErr.event == "bytes log file error"
        assert defaultErr.classType == "BytesLogFileError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesLogFileError(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            BytesLogFileError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileError.to_dict()
        createdError = BytesLogFileError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "bytesLogFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileError.to_json()
        createdError = BytesLogFileError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.bytesLogFileError.targetId
        assert createdError.eventType == "bytesLogFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileError.to_bytes()
        createdError = BytesLogFileError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, BytesLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.bytesLogFileError.targetId
        assert createdError.eventType == "bytesLogFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileError.set_target_from_file, self.bytesLogFileError.set_target_from_instance):
            self.bytesLogFileError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileError.targetId == 55
            assert self.bytesLogFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileError.targetClassName == "CustomFile"
            assert self.bytesLogFileError.targetClassId == 12
            assert self.bytesLogFileError.targetClassCode == 0x120
            assert self.bytesLogFileError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileError.targetId == 55
            assert self.bytesLogFileError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileError.lock()
        assert self.bytesLogFileError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileError.update({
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
        assert self.bytesLogFileError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileError.targetFileName == "updated.log"
        assert self.bytesLogFileError.targetFileSize == 88
        assert self.bytesLogFileError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileError.targetId == 43
        assert self.bytesLogFileError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileError(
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
            eventType="fileError_identity",
            event="bytes log file error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileError_identity",
            description="instance of bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes log file error of the core_identity",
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
                BytesLogFileError.__init_from_dict__(instance.to_dict()),
                BytesLogFileError.__init_from_json__(instance.to_json()),
                BytesLogFileError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileError, FileEvent)
        assert isinstance(self.bytesLogFileError, FileError)
        assert isinstance(self.bytesLogFileError, BytesFileEvent)
        assert isinstance(self.bytesLogFileError, BytesFileError)
        assert isinstance(self.bytesLogFileError, LogFileEvent)
        assert isinstance(self.bytesLogFileError, LogFileError)
        assert isinstance(self.bytesLogFileError, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileError.set_target_from_file, self.bytesLogFileError.set_target_from_instance):
            self.bytesLogFileError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileError.targetBytesFormat == "png"
            assert self.bytesLogFileError.targetBytesIsBinary == True

            checksum = self.bytesLogFileError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileError, attrName, newValue)
            assert getattr(self.bytesLogFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileError, attrName, badValue)

            assert getattr(self.bytesLogFileError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileError, attrName)
            assert getattr(self.bytesLogFileError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileError.check_attributes_conformity() == False
            assert self.bytesLogFileError.to_dict() == {}
            assert str(self.bytesLogFileError) == "class not conform"

            setattr(self.bytesLogFileError, f"_{attrName}", goodValue)
            assert self.bytesLogFileError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileError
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

        for setTarget in (self.bytesLogFileError.set_target_from_file, self.bytesLogFileError.set_target_from_instance):
            self.bytesLogFileError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileError.targetLogIsValid == True
            assert self.bytesLogFileError.targetLogEntryCount == 2
            assert self.bytesLogFileError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileError.targetLogIsValid == False
            assert self.bytesLogFileError.targetLogEntryCount == 2
            assert self.bytesLogFileError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileError, attrName, newValue)
            assert getattr(self.bytesLogFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileError, attrName, badValue)

            assert getattr(self.bytesLogFileError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileError, attrName)
            assert getattr(self.bytesLogFileError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileError.check_attributes_conformity() == False
            assert self.bytesLogFileError.to_dict() == {}
            assert str(self.bytesLogFileError) == "class not conform"

            setattr(self.bytesLogFileError, f"_{attrName}", goodValue)
            assert self.bytesLogFileError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)