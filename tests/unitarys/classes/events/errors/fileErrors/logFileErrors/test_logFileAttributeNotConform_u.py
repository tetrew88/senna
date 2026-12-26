"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAttributeNotConform import *

class Test_logFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the LogFileAttributeNotConform

            attribute:
                logFileAttributeNotConform: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_attributeName_conformity
                        check_expectedType_conformity
                        check_attributes_conformity
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileAttributeNotConform = LogFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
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
            event="log file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileAttributeNotConform, LogFileAttributeNotConform)
        assert isinstance(self.logFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.logFileAttributeNotConform, LogFileError)
        assert isinstance(self.logFileAttributeNotConform, LogFileEvent)
        assert isinstance(self.logFileAttributeNotConform, ClassError)
        assert isinstance(self.logFileAttributeNotConform, ClassEvent)
        assert isinstance(self.logFileAttributeNotConform, Error)
        assert isinstance(self.logFileAttributeNotConform, Event)
        assert isinstance(self.logFileAttributeNotConform, MainClass)
        assert isinstance(self.logFileAttributeNotConform, Exception)

        assert self.logFileAttributeNotConform.attributeName == "priority"
        assert self.logFileAttributeNotConform.expectedType == "int"
        assert self.logFileAttributeNotConform.eventType == "logFileError"
        assert self.logFileAttributeNotConform.eventCode == 422
        assert self.logFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "logFileError"
        assert defaultErr.event == "log file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.logFileAttributeNotConform.attributeName = "timeToLive"
        assert self.logFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.logFileAttributeNotConform.attributeName = 123

        self.logFileAttributeNotConform.expectedType = "str"
        assert self.logFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.logFileAttributeNotConform.expectedType = 123

        self.logFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.logFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.logFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileAttributeNotConform.to_dict()
        createdError = LogFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, LogFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = LogFileAttributeNotConform.__init_from_json__(self.logFileAttributeNotConform.to_json())
        assert isinstance(createdError, LogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = LogFileAttributeNotConform.__init_from_bytes__(self.logFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, LogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.logFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.logFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.logFileAttributeNotConform.check_attributes_conformity() == True

        assert self.logFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.logFileAttributeNotConform.attributeName == "tags"
        assert self.logFileAttributeNotConform.expectedType == "list"

        assert self.logFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.logFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.logFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = LogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.logFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.logFileAttributeNotConform)
        self.logFileAttributeNotConform._attributeName = 123
        assert self.logFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.logFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.logFileAttributeNotConform) == "class not conform"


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

        for setTarget in (self.logFileAttributeNotConform.set_target_from_file, self.logFileAttributeNotConform.set_target_from_instance):
            self.logFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileAttributeNotConform.targetId == 55
            assert self.logFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.logFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.logFileAttributeNotConform.targetClassId == 12
            assert self.logFileAttributeNotConform.targetClassCode == 0x120
            assert self.logFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.logFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.logFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.logFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileAttributeNotConform.targetId == 55
            assert self.logFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.logFileAttributeNotConform.lock()
        assert self.logFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.logFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileAttributeNotConform.update({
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
        assert self.logFileAttributeNotConform.targetFilePath == "data/updated.log"
        assert self.logFileAttributeNotConform.targetFileName == "updated.log"
        assert self.logFileAttributeNotConform.targetFileSize == 88
        assert self.logFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileAttributeNotConform.targetId == 43
        assert self.logFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileAttributeNotConform, attrName, new=badValue):
                assert self.logFileAttributeNotConform.check_attributes_conformity() == False
                assert self.logFileAttributeNotConform.to_dict() == {}
                assert str(self.logFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.logFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileAttributeNotConform)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.logFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.logFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.logFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.logFileAttributeNotConform.check_attributes_conformity() == False
                assert self.logFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.logFileAttributeNotConform.to_dict()
        checksum = self.logFileAttributeNotConform.checksum

        assert self.logFileAttributeNotConform.update(False) == False
        assert self.logFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.logFileAttributeNotConform.from_dict(False) == False

        with patch.object(FileAttributeNotConform, 'from_dict', return_value=False):
            assert self.logFileAttributeNotConform.from_dict(data) == False

        with patch.object(FileAttributeNotConform, 'to_dict', return_value=False):
            assert self.logFileAttributeNotConform.to_dict() == {}

        assert self.logFileAttributeNotConform.checksum == checksum

        self.logFileAttributeNotConform.lock()
        checksum = self.logFileAttributeNotConform.checksum
        assert self.logFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.logFileAttributeNotConform.from_dict(data) == False
        assert self.logFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            event="log file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of log file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file attribute not conform error_identity",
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
                LogFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                LogFileAttributeNotConform.__init_from_json__(instance.to_json()),
                LogFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileAttributeNotConform, FileEvent)
        assert isinstance(self.logFileAttributeNotConform, FileError)
        assert isinstance(self.logFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.logFileAttributeNotConform, LogFileEvent)
        assert isinstance(self.logFileAttributeNotConform, LogFileError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileAttributeNotConform.set_target_from_file, self.logFileAttributeNotConform.set_target_from_instance):
            self.logFileAttributeNotConform.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.logFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.logFileAttributeNotConform.targetLogIsValid == True
            assert self.logFileAttributeNotConform.targetLogEntryCount == 2
            assert self.logFileAttributeNotConform.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileAttributeNotConform.targetLogIsValid == False
            assert self.logFileAttributeNotConform.targetLogEntryCount == 2
            assert self.logFileAttributeNotConform.targetLogDamagedLineCount == 1

            checksum = self.logFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.logFileAttributeNotConform.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileAttributeNotConform()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileAttributeNotConform(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileAttributeNotConform, attrName, newValue)
            assert getattr(self.logFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileAttributeNotConform, attrName, badValue)

            assert getattr(self.logFileAttributeNotConform, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileAttributeNotConform, attrName)
            assert getattr(self.logFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.logFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.logFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.logFileAttributeNotConform.check_attributes_conformity() == False
            assert self.logFileAttributeNotConform.to_dict() == {}
            assert str(self.logFileAttributeNotConform) == "class not conform"

            setattr(self.logFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.logFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileAttributeNotConform.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileAttributeNotConform.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileAttributeNotConform
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileAttributeNotConform.to_dict()
        checksum = self.logFileAttributeNotConform.checksum

        assert self.logFileAttributeNotConform.update("not_a_dict") == False
        assert self.logFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.logFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.logFileAttributeNotConform.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileAttributeNotConform.checksum == checksum

        with mock.patch.object(FileAttributeNotConform, "to_dict", return_value=False):
            assert self.logFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(FileAttributeNotConform, "from_dict", return_value=False):
            assert self.logFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(FileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.logFileAttributeNotConform.check_attributes_conformity() == False

        self.logFileAttributeNotConform.lock()
        assert self.logFileAttributeNotConform.update({"targetLogIsValid": False}) == False
        assert self.logFileAttributeNotConform.from_dict(data) == False