"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileNotConform import *

class Test_logFileNotConform_u(unittest.TestCase):
    """
        testing class of the LogFileNotConform

            attribute:
                logFileNotConform: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileNotConform = LogFileNotConform(
            id=1,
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
            eventType="logFileError",
            event="log file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="LogFileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileNotConform, LogFileNotConform)
        assert isinstance(self.logFileNotConform, ClassNotConform)
        assert isinstance(self.logFileNotConform, LogFileError)
        assert isinstance(self.logFileNotConform, LogFileEvent)
        assert isinstance(self.logFileNotConform, ClassError)
        assert isinstance(self.logFileNotConform, ClassEvent)
        assert isinstance(self.logFileNotConform, Error)
        assert isinstance(self.logFileNotConform, Event)
        assert isinstance(self.logFileNotConform, MainClass)
        assert isinstance(self.logFileNotConform, Exception)

        assert self.logFileNotConform.id == 1
        assert self.logFileNotConform.targetId == 42
        assert self.logFileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileNotConform.eventType == "logFileError"
        assert self.logFileNotConform.event == "log file not conform"
        assert self.logFileNotConform.eventCode == 422
        assert self.logFileNotConform.classType == "LogFileNotConform"
        assert self.logFileNotConform.className == "LogFileNotConform"
        assert self.logFileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileError"
        assert defaultErr.event == "log file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "LogFileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            LogFileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            LogFileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            LogFileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileNotConform.to_dict()
        createdError = LogFileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, LogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "logFileError"
        assert createdError.event == "log file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileNotConform.to_json()
        createdError = LogFileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, LogFileError)
        assert createdError.eventType == "logFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileNotConform.to_bytes()
        createdError = LogFileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, LogFileError)
        assert createdError.eventType == "logFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileNotConform.set_target_from_file, self.logFileNotConform.set_target_from_instance):
            self.logFileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileNotConform.targetId == 55
            assert self.logFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.logFileNotConform.targetClassName == "CustomFile"
            assert self.logFileNotConform.targetClassId == 12
            assert self.logFileNotConform.targetClassCode == 0x120
            assert self.logFileNotConform.targetFilePath == sourceFile.filePath
            assert self.logFileNotConform.targetFileName == sourceFile.fileName
            assert self.logFileNotConform.targetFileSize == sourceFile.fileSize
            assert self.logFileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileNotConform.targetId == 55
            assert self.logFileNotConform.targetFileSize == sourceFile.fileSize

        self.logFileNotConform.lock()
        assert self.logFileNotConform.set_target_from_file(sourceFile) == False
        assert self.logFileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileNotConform.update({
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
        assert self.logFileNotConform.targetFilePath == "data/updated.log"
        assert self.logFileNotConform.targetFileName == "updated.log"
        assert self.logFileNotConform.targetFileSize == 88
        assert self.logFileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileNotConform.targetId == 43
        assert self.logFileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileNotConform, attrName, new=badValue):
                assert self.logFileNotConform.check_attributes_conformity() == False
                assert self.logFileNotConform.to_dict() == {}
                assert str(self.logFileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.logFileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileNotConform)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.logFileNotConform.to_dict()
        checksum = self.logFileNotConform.checksum

        assert self.logFileNotConform.update(False) == False
        assert self.logFileNotConform.update({"unknownOnly": 123}) == False
        assert self.logFileNotConform.from_dict(False) == False
        assert self.logFileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(FileNotConform, 'from_dict', return_value=False):
            assert self.logFileNotConform.from_dict(data) == False

        with patch.object(FileNotConform, 'to_dict', return_value=False):
            assert self.logFileNotConform.to_dict() == {}

        assert self.logFileNotConform.checksum == checksum

        self.logFileNotConform.lock()
        checksum = self.logFileNotConform.checksum
        assert self.logFileNotConform.update({"targetFileSize": 999}) == False
        assert self.logFileNotConform.from_dict(data) == False
        assert self.logFileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileNotConform(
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
            event="log file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of log file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file not conform error_identity",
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
                LogFileNotConform.__init_from_dict__(instance.to_dict()),
                LogFileNotConform.__init_from_json__(instance.to_json()),
                LogFileNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileNotConform, FileEvent)
        assert isinstance(self.logFileNotConform, FileError)
        assert isinstance(self.logFileNotConform, FileNotConform)
        assert isinstance(self.logFileNotConform, LogFileEvent)
        assert isinstance(self.logFileNotConform, LogFileError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileNotConform.set_target_from_file, self.logFileNotConform.set_target_from_instance):
            self.logFileNotConform.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.logFileNotConform.targetFilePath == sourceFile.filePath
            assert self.logFileNotConform.targetLogIsValid == True
            assert self.logFileNotConform.targetLogEntryCount == 2
            assert self.logFileNotConform.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileNotConform.targetLogIsValid == False
            assert self.logFileNotConform.targetLogEntryCount == 2
            assert self.logFileNotConform.targetLogDamagedLineCount == 1

            checksum = self.logFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.logFileNotConform.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileNotConform()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileNotConform(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileNotConform(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileNotConform(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileNotConform, attrName, newValue)
            assert getattr(self.logFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileNotConform, attrName, badValue)

            assert getattr(self.logFileNotConform, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileNotConform, attrName)
            assert getattr(self.logFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.logFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.logFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.logFileNotConform.check_attributes_conformity() == False
            assert self.logFileNotConform.to_dict() == {}
            assert str(self.logFileNotConform) == "class not conform"

            setattr(self.logFileNotConform, f"_{attrName}", goodValue)
            assert self.logFileNotConform.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileNotConform.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileNotConform.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileNotConform
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileNotConform.to_dict()
        checksum = self.logFileNotConform.checksum

        assert self.logFileNotConform.update("not_a_dict") == False
        assert self.logFileNotConform.update({"unknownKey": 1}) == False
        assert self.logFileNotConform.from_dict("not_a_dict") == False
        assert self.logFileNotConform.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileNotConform.checksum == checksum

        with mock.patch.object(FileNotConform, "to_dict", return_value=False):
            assert self.logFileNotConform.to_dict() == {}
        with mock.patch.object(FileNotConform, "from_dict", return_value=False):
            assert self.logFileNotConform.from_dict(data) == False
        with mock.patch.object(FileNotConform, "check_attributes_conformity", return_value=False):
            assert self.logFileNotConform.check_attributes_conformity() == False

        self.logFileNotConform.lock()
        assert self.logFileNotConform.update({"targetLogIsValid": False}) == False
        assert self.logFileNotConform.from_dict(data) == False