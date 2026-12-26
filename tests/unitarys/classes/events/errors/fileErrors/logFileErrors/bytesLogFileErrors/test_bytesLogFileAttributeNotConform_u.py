"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAttributeNotConform import *

class Test_bytesLogFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the BytesLogFileAttributeNotConform

            attribute:
                bytesLogFileAttributeNotConform: class to test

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
        self.bytesLogFileAttributeNotConform = BytesLogFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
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
            event="bytes log file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileAttributeNotConform",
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
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesLogFileAttributeNotConform)
        assert isinstance(self.bytesLogFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesLogFileError)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, ClassError)
        assert isinstance(self.bytesLogFileAttributeNotConform, ClassEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, Error)
        assert isinstance(self.bytesLogFileAttributeNotConform, Event)
        assert isinstance(self.bytesLogFileAttributeNotConform, MainClass)
        assert isinstance(self.bytesLogFileAttributeNotConform, Exception)

        assert self.bytesLogFileAttributeNotConform.attributeName == "priority"
        assert self.bytesLogFileAttributeNotConform.expectedType == "int"
        assert self.bytesLogFileAttributeNotConform.eventType == "bytesLogFileError"
        assert self.bytesLogFileAttributeNotConform.eventCode == 422
        assert self.bytesLogFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "bytesLogFileError"
        assert defaultErr.event == "bytes log file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesLogFileAttributeNotConform.attributeName = "timeToLive"
        assert self.bytesLogFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.bytesLogFileAttributeNotConform.attributeName = 123

        self.bytesLogFileAttributeNotConform.expectedType = "str"
        assert self.bytesLogFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.bytesLogFileAttributeNotConform.expectedType = 123

        self.bytesLogFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.bytesLogFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.bytesLogFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileAttributeNotConform.to_dict()
        createdError = BytesLogFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, BytesLogFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = BytesLogFileAttributeNotConform.__init_from_json__(self.bytesLogFileAttributeNotConform.to_json())
        assert isinstance(createdError, BytesLogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = BytesLogFileAttributeNotConform.__init_from_bytes__(self.bytesLogFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, BytesLogFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.bytesLogFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.bytesLogFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == True

        assert self.bytesLogFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.bytesLogFileAttributeNotConform.attributeName == "tags"
        assert self.bytesLogFileAttributeNotConform.expectedType == "list"

        assert self.bytesLogFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesLogFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.bytesLogFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = BytesLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesLogFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.bytesLogFileAttributeNotConform)
        self.bytesLogFileAttributeNotConform._attributeName = 123
        assert self.bytesLogFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.bytesLogFileAttributeNotConform) == "class not conform"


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

        for setTarget in (self.bytesLogFileAttributeNotConform.set_target_from_file, self.bytesLogFileAttributeNotConform.set_target_from_instance):
            self.bytesLogFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAttributeNotConform.targetId == 55
            assert self.bytesLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.bytesLogFileAttributeNotConform.targetClassId == 12
            assert self.bytesLogFileAttributeNotConform.targetClassCode == 0x120
            assert self.bytesLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.bytesLogFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileAttributeNotConform.targetId == 55
            assert self.bytesLogFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.bytesLogFileAttributeNotConform.lock()
        assert self.bytesLogFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileAttributeNotConform.update({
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
        assert self.bytesLogFileAttributeNotConform.targetFilePath == "data/updated.log"
        assert self.bytesLogFileAttributeNotConform.targetFileName == "updated.log"
        assert self.bytesLogFileAttributeNotConform.targetFileSize == 88
        assert self.bytesLogFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileAttributeNotConform.targetId == 43
        assert self.bytesLogFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileAttributeNotConform, attrName, new=badValue):
                assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesLogFileAttributeNotConform.to_dict() == {}
                assert str(self.bytesLogFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileAttributeNotConform)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.bytesLogFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.bytesLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesLogFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.bytesLogFileAttributeNotConform.to_dict()
        checksum = self.bytesLogFileAttributeNotConform.checksum

        assert self.bytesLogFileAttributeNotConform.update(False) == False
        assert self.bytesLogFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.bytesLogFileAttributeNotConform.from_dict(False) == False

        with patch.object(BytesFileAttributeNotConform, 'from_dict', return_value=False):
            assert self.bytesLogFileAttributeNotConform.from_dict(data) == False

        with patch.object(BytesFileAttributeNotConform, 'to_dict', return_value=False):
            assert self.bytesLogFileAttributeNotConform.to_dict() == {}

        assert self.bytesLogFileAttributeNotConform.checksum == checksum

        self.bytesLogFileAttributeNotConform.lock()
        checksum = self.bytesLogFileAttributeNotConform.checksum
        assert self.bytesLogFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.bytesLogFileAttributeNotConform.from_dict(data) == False
        assert self.bytesLogFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            event="bytes log file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of bytes log file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file attribute not conform error_identity",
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
                BytesLogFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                BytesLogFileAttributeNotConform.__init_from_json__(instance.to_json()),
                BytesLogFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileAttributeNotConform, FileEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, FileError)
        assert isinstance(self.bytesLogFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesFileEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesFileError)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesFileAttributeNotConform)
        assert isinstance(self.bytesLogFileAttributeNotConform, LogFileEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, LogFileError)
        assert isinstance(self.bytesLogFileAttributeNotConform, LogFileAttributeNotConform)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAttributeNotConform, BytesLogFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAttributeNotConform.set_target_from_file, self.bytesLogFileAttributeNotConform.set_target_from_instance):
            self.bytesLogFileAttributeNotConform.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAttributeNotConform.targetBytesIsAnalyzed == True
            assert self.bytesLogFileAttributeNotConform.targetBytesFormat == "png"
            assert self.bytesLogFileAttributeNotConform.targetBytesIsBinary == True

            checksum = self.bytesLogFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAttributeNotConform.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileAttributeNotConform()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileAttributeNotConform, attrName, newValue)
            assert getattr(self.bytesLogFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAttributeNotConform, attrName, badValue)

            assert getattr(self.bytesLogFileAttributeNotConform, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileAttributeNotConform, attrName)
            assert getattr(self.bytesLogFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False
            assert self.bytesLogFileAttributeNotConform.to_dict() == {}
            assert str(self.bytesLogFileAttributeNotConform) == "class not conform"

            setattr(self.bytesLogFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileAttributeNotConform.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileAttributeNotConform.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAttributeNotConform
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

        for setTarget in (self.bytesLogFileAttributeNotConform.set_target_from_file, self.bytesLogFileAttributeNotConform.set_target_from_instance):
            self.bytesLogFileAttributeNotConform.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAttributeNotConform.targetLogIsValid == True
            assert self.bytesLogFileAttributeNotConform.targetLogEntryCount == 2
            assert self.bytesLogFileAttributeNotConform.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileAttributeNotConform.targetLogIsValid == False
            assert self.bytesLogFileAttributeNotConform.targetLogEntryCount == 2
            assert self.bytesLogFileAttributeNotConform.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAttributeNotConform.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileAttributeNotConform()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAttributeNotConform(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileAttributeNotConform, attrName, newValue)
            assert getattr(self.bytesLogFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAttributeNotConform, attrName, badValue)

            assert getattr(self.bytesLogFileAttributeNotConform, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileAttributeNotConform, attrName)
            assert getattr(self.bytesLogFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False
            assert self.bytesLogFileAttributeNotConform.to_dict() == {}
            assert str(self.bytesLogFileAttributeNotConform) == "class not conform"

            setattr(self.bytesLogFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileAttributeNotConform.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileAttributeNotConform.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAttributeNotConform
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileAttributeNotConform.to_dict()
        checksum = self.bytesLogFileAttributeNotConform.checksum

        assert self.bytesLogFileAttributeNotConform.update("not_a_dict") == False
        assert self.bytesLogFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.bytesLogFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.bytesLogFileAttributeNotConform.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAttributeNotConform.checksum == checksum

        with mock.patch.object(BytesFileAttributeNotConform, "to_dict", return_value=False):
            assert self.bytesLogFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(BytesFileAttributeNotConform, "from_dict", return_value=False):
            assert self.bytesLogFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(BytesFileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileAttributeNotConform.check_attributes_conformity() == False

        self.bytesLogFileAttributeNotConform.lock()
        assert self.bytesLogFileAttributeNotConform.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAttributeNotConform.from_dict(data) == False