"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAttributeNotConform import *

class Test_jsonLogFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the JsonLogFileAttributeNotConform

            attribute:
                jsonLogFileAttributeNotConform: class to test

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
        self.jsonLogFileAttributeNotConform = JsonLogFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileError",
            event="json log file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileAttributeNotConform",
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
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonLogFileAttributeNotConform)
        assert isinstance(self.jsonLogFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonLogFileError)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, ClassError)
        assert isinstance(self.jsonLogFileAttributeNotConform, ClassEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, Error)
        assert isinstance(self.jsonLogFileAttributeNotConform, Event)
        assert isinstance(self.jsonLogFileAttributeNotConform, MainClass)
        assert isinstance(self.jsonLogFileAttributeNotConform, Exception)

        assert self.jsonLogFileAttributeNotConform.attributeName == "priority"
        assert self.jsonLogFileAttributeNotConform.expectedType == "int"
        assert self.jsonLogFileAttributeNotConform.eventType == "jsonLogFileError"
        assert self.jsonLogFileAttributeNotConform.eventCode == 422
        assert self.jsonLogFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "jsonLogFileError"
        assert defaultErr.event == "json log file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonLogFileAttributeNotConform.attributeName = "timeToLive"
        assert self.jsonLogFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.jsonLogFileAttributeNotConform.attributeName = 123

        self.jsonLogFileAttributeNotConform.expectedType = "str"
        assert self.jsonLogFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.jsonLogFileAttributeNotConform.expectedType = 123

        self.jsonLogFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.jsonLogFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.jsonLogFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileAttributeNotConform.to_dict()
        createdError = JsonLogFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = JsonLogFileAttributeNotConform.__init_from_json__(self.jsonLogFileAttributeNotConform.to_json())
        assert isinstance(createdError, JsonLogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = JsonLogFileAttributeNotConform.__init_from_bytes__(self.jsonLogFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, JsonLogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.jsonLogFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.jsonLogFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == True

        assert self.jsonLogFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.jsonLogFileAttributeNotConform.attributeName == "tags"
        assert self.jsonLogFileAttributeNotConform.expectedType == "list"

        assert self.jsonLogFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonLogFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.jsonLogFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = JsonLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonLogFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.jsonLogFileAttributeNotConform)
        self.jsonLogFileAttributeNotConform._attributeName = 123
        assert self.jsonLogFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.jsonLogFileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileAttributeNotConform.set_target_from_file, self.jsonLogFileAttributeNotConform.set_target_from_instance):
            self.jsonLogFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAttributeNotConform.targetId == 55
            assert self.jsonLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.jsonLogFileAttributeNotConform.targetClassId == 12
            assert self.jsonLogFileAttributeNotConform.targetClassCode == 0x120
            assert self.jsonLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.jsonLogFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileAttributeNotConform.targetId == 55
            assert self.jsonLogFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.jsonLogFileAttributeNotConform.lock()
        assert self.jsonLogFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileAttributeNotConform.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.jsonLogFileAttributeNotConform.targetFilePath == "data/updated.log"
        assert self.jsonLogFileAttributeNotConform.targetFileName == "updated.log"
        assert self.jsonLogFileAttributeNotConform.targetFileSize == 88
        assert self.jsonLogFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileAttributeNotConform.targetId == 43
        assert self.jsonLogFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileAttributeNotConform, attrName, new=badValue):
                assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonLogFileAttributeNotConform.to_dict() == {}
                assert str(self.jsonLogFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileAttributeNotConform)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.jsonLogFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.jsonLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False
                assert self.jsonLogFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.jsonLogFileAttributeNotConform.to_dict()
        checksum = self.jsonLogFileAttributeNotConform.checksum

        assert self.jsonLogFileAttributeNotConform.update(False) == False
        assert self.jsonLogFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileAttributeNotConform.from_dict(False) == False

        with patch.object(JsonFileAttributeNotConform, 'from_dict', return_value=False):
            assert self.jsonLogFileAttributeNotConform.from_dict(data) == False

        with patch.object(JsonFileAttributeNotConform, 'to_dict', return_value=False):
            assert self.jsonLogFileAttributeNotConform.to_dict() == {}

        assert self.jsonLogFileAttributeNotConform.checksum == checksum

        self.jsonLogFileAttributeNotConform.lock()
        checksum = self.jsonLogFileAttributeNotConform.checksum
        assert self.jsonLogFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.jsonLogFileAttributeNotConform.from_dict(data) == False
        assert self.jsonLogFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json log file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of json log file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file attribute not conform error_identity",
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
                JsonLogFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                JsonLogFileAttributeNotConform.__init_from_json__(instance.to_json()),
                JsonLogFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileAttributeNotConform, FileEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, FileError)
        assert isinstance(self.jsonLogFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonFileEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonFileError)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonFileAttributeNotConform)
        assert isinstance(self.jsonLogFileAttributeNotConform, LogFileEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, LogFileError)
        assert isinstance(self.jsonLogFileAttributeNotConform, LogFileAttributeNotConform)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAttributeNotConform, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileAttributeNotConform.set_target_from_file, self.jsonLogFileAttributeNotConform.set_target_from_instance):
            self.jsonLogFileAttributeNotConform.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAttributeNotConform.targetJsonIsValid == True
            assert self.jsonLogFileAttributeNotConform.targetJsonRootType == "lines"
            assert self.jsonLogFileAttributeNotConform.targetJsonLength == 2

            checksum = self.jsonLogFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAttributeNotConform.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileAttributeNotConform()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileAttributeNotConform, attrName, newValue)
            assert getattr(self.jsonLogFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAttributeNotConform, attrName, badValue)

            assert getattr(self.jsonLogFileAttributeNotConform, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAttributeNotConform, attrName)
            assert getattr(self.jsonLogFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False
            assert self.jsonLogFileAttributeNotConform.to_dict() == {}
            assert str(self.jsonLogFileAttributeNotConform) == "class not conform"

            setattr(self.jsonLogFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileAttributeNotConform.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileAttributeNotConform.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAttributeNotConform
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.jsonLogFileAttributeNotConform.set_target_from_file, self.jsonLogFileAttributeNotConform.set_target_from_instance):
            self.jsonLogFileAttributeNotConform.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAttributeNotConform.targetLogIsValid == True
            assert self.jsonLogFileAttributeNotConform.targetLogEntryCount == 2
            assert self.jsonLogFileAttributeNotConform.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileAttributeNotConform.targetLogIsValid == False
            assert self.jsonLogFileAttributeNotConform.targetLogEntryCount == 2
            assert self.jsonLogFileAttributeNotConform.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAttributeNotConform.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileAttributeNotConform()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAttributeNotConform(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileAttributeNotConform, attrName, newValue)
            assert getattr(self.jsonLogFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAttributeNotConform, attrName, badValue)

            assert getattr(self.jsonLogFileAttributeNotConform, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAttributeNotConform, attrName)
            assert getattr(self.jsonLogFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False
            assert self.jsonLogFileAttributeNotConform.to_dict() == {}
            assert str(self.jsonLogFileAttributeNotConform) == "class not conform"

            setattr(self.jsonLogFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileAttributeNotConform.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileAttributeNotConform.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAttributeNotConform
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileAttributeNotConform.to_dict()
        checksum = self.jsonLogFileAttributeNotConform.checksum

        assert self.jsonLogFileAttributeNotConform.update("not_a_dict") == False
        assert self.jsonLogFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.jsonLogFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.jsonLogFileAttributeNotConform.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAttributeNotConform.checksum == checksum

        with mock.patch.object(JsonFileAttributeNotConform, "to_dict", return_value=False):
            assert self.jsonLogFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(JsonFileAttributeNotConform, "from_dict", return_value=False):
            assert self.jsonLogFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(JsonFileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileAttributeNotConform.check_attributes_conformity() == False

        self.jsonLogFileAttributeNotConform.lock()
        assert self.jsonLogFileAttributeNotConform.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAttributeNotConform.from_dict(data) == False