"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessDenied import *

class Test_logFileAccessDenied_u(unittest.TestCase):
    """
        testing class of the LogFileAccessDenied

            attribute:
                logFileAccessDenied: class to test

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
        self.logFileAccessDenied = LogFileAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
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
            eventType="logFileAccessError",
            event="log file access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="LogFileAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileAccessDenied, LogFileAccessDenied)
        assert isinstance(self.logFileAccessDenied, FileAccessError)
        assert isinstance(self.logFileAccessDenied, ClassAccessError)
        assert isinstance(self.logFileAccessDenied, ClassAccessEvent)
        assert isinstance(self.logFileAccessDenied, ClassError)
        assert isinstance(self.logFileAccessDenied, LogFileError)
        assert isinstance(self.logFileAccessDenied, LogFileEvent)
        assert isinstance(self.logFileAccessDenied, ClassEvent)
        assert isinstance(self.logFileAccessDenied, Error)
        assert isinstance(self.logFileAccessDenied, Event)
        assert isinstance(self.logFileAccessDenied, MainClass)
        assert isinstance(self.logFileAccessDenied, Exception)

        assert self.logFileAccessDenied.id == 1
        assert self.logFileAccessDenied.accessorName == "unauthorizedActor"
        assert self.logFileAccessDenied.accessType == "read"
        assert self.logFileAccessDenied.targetId == 42
        assert self.logFileAccessDenied.eventType == "logFileAccessError"
        assert self.logFileAccessDenied.event == "log file access denied"
        assert self.logFileAccessDenied.eventCode == 403
        assert self.logFileAccessDenied.eventLevel == 3
        assert self.logFileAccessDenied.classType == "LogFileAccessDenied"
        assert self.logFileAccessDenied.className == "LogFileAccessDenied"
        assert self.logFileAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileAccessError"
        assert defaultErr.event == "log file access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "LogFileAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileAccessDenied):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            LogFileAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            LogFileAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileAccessDenied.to_dict()
        createdError = LogFileAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileAccessDenied.to_json()
        createdError = LogFileAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileAccessDenied.to_bytes()
        createdError = LogFileAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileAccessDenied.set_target_from_file, self.logFileAccessDenied.set_target_from_instance):
            self.logFileAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileAccessDenied.targetId == 55
            assert self.logFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.logFileAccessDenied.targetClassName == "CustomFile"
            assert self.logFileAccessDenied.targetClassId == 12
            assert self.logFileAccessDenied.targetClassCode == 0x120
            assert self.logFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.logFileAccessDenied.targetFileName == sourceFile.fileName
            assert self.logFileAccessDenied.targetFileSize == sourceFile.fileSize
            assert self.logFileAccessDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileAccessDenied.targetId == 55
            assert self.logFileAccessDenied.targetFileSize == sourceFile.fileSize

        self.logFileAccessDenied.lock()
        assert self.logFileAccessDenied.set_target_from_file(sourceFile) == False
        assert self.logFileAccessDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileAccessDenied.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileAccessDenied.update({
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
        assert self.logFileAccessDenied.targetFilePath == "data/updated.log"
        assert self.logFileAccessDenied.targetFileName == "updated.log"
        assert self.logFileAccessDenied.targetFileSize == 88
        assert self.logFileAccessDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileAccessDenied.targetId == 43
        assert self.logFileAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessError_identity",
            event="log file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of log file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file access denied error_identity",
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
                LogFileAccessDenied.__init_from_dict__(instance.to_dict()),
                LogFileAccessDenied.__init_from_json__(instance.to_json()),
                LogFileAccessDenied.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileAccessDenied, FileEvent)
        assert isinstance(self.logFileAccessDenied, FileError)
        assert isinstance(self.logFileAccessDenied, FileAccessError)
        assert isinstance(self.logFileAccessDenied, FileAccessDenied)
        assert isinstance(self.logFileAccessDenied, LogFileEvent)
        assert isinstance(self.logFileAccessDenied, LogFileError)
        assert isinstance(self.logFileAccessDenied, LogFileAccessError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileAccessDenied.set_target_from_file, self.logFileAccessDenied.set_target_from_instance):
            self.logFileAccessDenied.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.logFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.logFileAccessDenied.targetLogIsValid == True
            assert self.logFileAccessDenied.targetLogEntryCount == 2
            assert self.logFileAccessDenied.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileAccessDenied.targetLogIsValid == False
            assert self.logFileAccessDenied.targetLogEntryCount == 2
            assert self.logFileAccessDenied.targetLogDamagedLineCount == 1

            checksum = self.logFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.logFileAccessDenied.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileAccessDenied()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileAccessDenied(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileAccessDenied(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileAccessDenied(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileAccessDenied, attrName, newValue)
            assert getattr(self.logFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileAccessDenied, attrName, badValue)

            assert getattr(self.logFileAccessDenied, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileAccessDenied, attrName)
            assert getattr(self.logFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.logFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.logFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.logFileAccessDenied.check_attributes_conformity() == False
            assert self.logFileAccessDenied.to_dict() == {}
            assert str(self.logFileAccessDenied) == "class not conform"

            setattr(self.logFileAccessDenied, f"_{attrName}", goodValue)
            assert self.logFileAccessDenied.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileAccessDenied.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileAccessDenied.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileAccessDenied
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileAccessDenied.to_dict()
        checksum = self.logFileAccessDenied.checksum

        assert self.logFileAccessDenied.update("not_a_dict") == False
        assert self.logFileAccessDenied.update({"unknownKey": 1}) == False
        assert self.logFileAccessDenied.from_dict("not_a_dict") == False
        assert self.logFileAccessDenied.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileAccessDenied.checksum == checksum

        with mock.patch.object(FileAccessDenied, "to_dict", return_value=False):
            assert self.logFileAccessDenied.to_dict() == {}
        with mock.patch.object(FileAccessDenied, "from_dict", return_value=False):
            assert self.logFileAccessDenied.from_dict(data) == False
        with mock.patch.object(FileAccessDenied, "check_attributes_conformity", return_value=False):
            assert self.logFileAccessDenied.check_attributes_conformity() == False

        self.logFileAccessDenied.lock()
        assert self.logFileAccessDenied.update({"targetLogIsValid": False}) == False
        assert self.logFileAccessDenied.from_dict(data) == False