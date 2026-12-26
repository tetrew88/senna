"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileNotConform import *

class Test_jsonLogFileNotConform_u(unittest.TestCase):
    """
        testing class of the JsonLogFileNotConform

            attribute:
                jsonLogFileNotConform: class to test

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
        self.jsonLogFileNotConform = JsonLogFileNotConform(
            id=1,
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
            event="json log file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonLogFileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileNotConform",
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
        assert isinstance(self.jsonLogFileNotConform, JsonLogFileNotConform)
        assert isinstance(self.jsonLogFileNotConform, ClassNotConform)
        assert isinstance(self.jsonLogFileNotConform, JsonLogFileError)
        assert isinstance(self.jsonLogFileNotConform, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileNotConform, ClassError)
        assert isinstance(self.jsonLogFileNotConform, ClassEvent)
        assert isinstance(self.jsonLogFileNotConform, Error)
        assert isinstance(self.jsonLogFileNotConform, Event)
        assert isinstance(self.jsonLogFileNotConform, MainClass)
        assert isinstance(self.jsonLogFileNotConform, Exception)

        assert self.jsonLogFileNotConform.id == 1
        assert self.jsonLogFileNotConform.targetId == 42
        assert self.jsonLogFileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileNotConform.eventType == "jsonLogFileError"
        assert self.jsonLogFileNotConform.event == "json log file not conform"
        assert self.jsonLogFileNotConform.eventCode == 422
        assert self.jsonLogFileNotConform.classType == "JsonLogFileNotConform"
        assert self.jsonLogFileNotConform.className == "JsonLogFileNotConform"
        assert self.jsonLogFileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileError"
        assert defaultErr.event == "json log file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "JsonLogFileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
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
            JsonLogFileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileNotConform.to_dict()
        createdError = JsonLogFileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, JsonLogFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "jsonLogFileError"
        assert createdError.event == "json log file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileNotConform.to_json()
        createdError = JsonLogFileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.eventType == "jsonLogFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileNotConform.to_bytes()
        createdError = JsonLogFileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.eventType == "jsonLogFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileNotConform.set_target_from_file, self.jsonLogFileNotConform.set_target_from_instance):
            self.jsonLogFileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileNotConform.targetId == 55
            assert self.jsonLogFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileNotConform.targetClassName == "CustomFile"
            assert self.jsonLogFileNotConform.targetClassId == 12
            assert self.jsonLogFileNotConform.targetClassCode == 0x120
            assert self.jsonLogFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileNotConform.targetFileName == sourceFile.fileName
            assert self.jsonLogFileNotConform.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileNotConform.targetId == 55
            assert self.jsonLogFileNotConform.targetFileSize == sourceFile.fileSize

        self.jsonLogFileNotConform.lock()
        assert self.jsonLogFileNotConform.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileNotConform.update({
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
        assert self.jsonLogFileNotConform.targetFilePath == "data/updated.log"
        assert self.jsonLogFileNotConform.targetFileName == "updated.log"
        assert self.jsonLogFileNotConform.targetFileSize == 88
        assert self.jsonLogFileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileNotConform.targetId == 43
        assert self.jsonLogFileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileNotConform, attrName, new=badValue):
                assert self.jsonLogFileNotConform.check_attributes_conformity() == False
                assert self.jsonLogFileNotConform.to_dict() == {}
                assert str(self.jsonLogFileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileNotConform)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileNotConform.to_dict()
        checksum = self.jsonLogFileNotConform.checksum

        assert self.jsonLogFileNotConform.update(False) == False
        assert self.jsonLogFileNotConform.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileNotConform.from_dict(False) == False
        assert self.jsonLogFileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileNotConform, 'from_dict', return_value=False):
            assert self.jsonLogFileNotConform.from_dict(data) == False

        with patch.object(JsonFileNotConform, 'to_dict', return_value=False):
            assert self.jsonLogFileNotConform.to_dict() == {}

        assert self.jsonLogFileNotConform.checksum == checksum

        self.jsonLogFileNotConform.lock()
        checksum = self.jsonLogFileNotConform.checksum
        assert self.jsonLogFileNotConform.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileNotConform.from_dict(data) == False
        assert self.jsonLogFileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileNotConform(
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
            event="json log file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of json log file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file not conform error_identity",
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
                JsonLogFileNotConform.__init_from_dict__(instance.to_dict()),
                JsonLogFileNotConform.__init_from_json__(instance.to_json()),
                JsonLogFileNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileNotConform, FileEvent)
        assert isinstance(self.jsonLogFileNotConform, FileError)
        assert isinstance(self.jsonLogFileNotConform, FileNotConform)
        assert isinstance(self.jsonLogFileNotConform, JsonFileEvent)
        assert isinstance(self.jsonLogFileNotConform, JsonFileError)
        assert isinstance(self.jsonLogFileNotConform, JsonFileNotConform)
        assert isinstance(self.jsonLogFileNotConform, LogFileEvent)
        assert isinstance(self.jsonLogFileNotConform, LogFileError)
        assert isinstance(self.jsonLogFileNotConform, LogFileNotConform)
        assert isinstance(self.jsonLogFileNotConform, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileNotConform, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileNotConform.set_target_from_file, self.jsonLogFileNotConform.set_target_from_instance):
            self.jsonLogFileNotConform.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileNotConform.targetJsonIsValid == True
            assert self.jsonLogFileNotConform.targetJsonRootType == "lines"
            assert self.jsonLogFileNotConform.targetJsonLength == 2

            checksum = self.jsonLogFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileNotConform.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileNotConform()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileNotConform, attrName, newValue)
            assert getattr(self.jsonLogFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileNotConform, attrName, badValue)

            assert getattr(self.jsonLogFileNotConform, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileNotConform, attrName)
            assert getattr(self.jsonLogFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileNotConform.check_attributes_conformity() == False
            assert self.jsonLogFileNotConform.to_dict() == {}
            assert str(self.jsonLogFileNotConform) == "class not conform"

            setattr(self.jsonLogFileNotConform, f"_{attrName}", goodValue)
            assert self.jsonLogFileNotConform.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileNotConform.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileNotConform.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileNotConform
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

        for setTarget in (self.jsonLogFileNotConform.set_target_from_file, self.jsonLogFileNotConform.set_target_from_instance):
            self.jsonLogFileNotConform.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileNotConform.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileNotConform.targetLogIsValid == True
            assert self.jsonLogFileNotConform.targetLogEntryCount == 2
            assert self.jsonLogFileNotConform.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileNotConform.targetLogIsValid == False
            assert self.jsonLogFileNotConform.targetLogEntryCount == 2
            assert self.jsonLogFileNotConform.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileNotConform.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileNotConform()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileNotConform(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileNotConform, attrName, newValue)
            assert getattr(self.jsonLogFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileNotConform, attrName, badValue)

            assert getattr(self.jsonLogFileNotConform, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileNotConform, attrName)
            assert getattr(self.jsonLogFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileNotConform.check_attributes_conformity() == False
            assert self.jsonLogFileNotConform.to_dict() == {}
            assert str(self.jsonLogFileNotConform) == "class not conform"

            setattr(self.jsonLogFileNotConform, f"_{attrName}", goodValue)
            assert self.jsonLogFileNotConform.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileNotConform.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileNotConform.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileNotConform
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileNotConform.to_dict()
        checksum = self.jsonLogFileNotConform.checksum

        assert self.jsonLogFileNotConform.update("not_a_dict") == False
        assert self.jsonLogFileNotConform.update({"unknownKey": 1}) == False
        assert self.jsonLogFileNotConform.from_dict("not_a_dict") == False
        assert self.jsonLogFileNotConform.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileNotConform.checksum == checksum

        with mock.patch.object(JsonFileNotConform, "to_dict", return_value=False):
            assert self.jsonLogFileNotConform.to_dict() == {}
        with mock.patch.object(JsonFileNotConform, "from_dict", return_value=False):
            assert self.jsonLogFileNotConform.from_dict(data) == False
        with mock.patch.object(JsonFileNotConform, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileNotConform.check_attributes_conformity() == False

        self.jsonLogFileNotConform.lock()
        assert self.jsonLogFileNotConform.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileNotConform.from_dict(data) == False