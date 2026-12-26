"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAttributeNotConform import *

class Test_bytesFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the BytesFileAttributeNotConform

            attribute:
                bytesFileAttributeNotConform: class to test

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
        self.bytesFileAttributeNotConform = BytesFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileError",
            event="bytes file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileAttributeNotConform",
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
        assert isinstance(self.bytesFileAttributeNotConform, BytesFileAttributeNotConform)
        assert isinstance(self.bytesFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.bytesFileAttributeNotConform, BytesFileError)
        assert isinstance(self.bytesFileAttributeNotConform, BytesFileEvent)
        assert isinstance(self.bytesFileAttributeNotConform, ClassError)
        assert isinstance(self.bytesFileAttributeNotConform, ClassEvent)
        assert isinstance(self.bytesFileAttributeNotConform, Error)
        assert isinstance(self.bytesFileAttributeNotConform, Event)
        assert isinstance(self.bytesFileAttributeNotConform, MainClass)
        assert isinstance(self.bytesFileAttributeNotConform, Exception)

        assert self.bytesFileAttributeNotConform.attributeName == "priority"
        assert self.bytesFileAttributeNotConform.expectedType == "int"
        assert self.bytesFileAttributeNotConform.eventType == "bytesFileError"
        assert self.bytesFileAttributeNotConform.eventCode == 422
        assert self.bytesFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "bytesFileError"
        assert defaultErr.event == "bytes file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesFileAttributeNotConform.attributeName = "timeToLive"
        assert self.bytesFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.bytesFileAttributeNotConform.attributeName = 123

        self.bytesFileAttributeNotConform.expectedType = "str"
        assert self.bytesFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.bytesFileAttributeNotConform.expectedType = 123

        self.bytesFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.bytesFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.bytesFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileAttributeNotConform.to_dict()
        createdError = BytesFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, BytesFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = BytesFileAttributeNotConform.__init_from_json__(self.bytesFileAttributeNotConform.to_json())
        assert isinstance(createdError, BytesFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = BytesFileAttributeNotConform.__init_from_bytes__(self.bytesFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, BytesFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.bytesFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.bytesFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.bytesFileAttributeNotConform.check_attributes_conformity() == True

        assert self.bytesFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.bytesFileAttributeNotConform.attributeName == "tags"
        assert self.bytesFileAttributeNotConform.expectedType == "list"

        assert self.bytesFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.bytesFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = BytesFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.bytesFileAttributeNotConform)
        self.bytesFileAttributeNotConform._attributeName = 123
        assert self.bytesFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.bytesFileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileAttributeNotConform.set_target_from_file, self.bytesFileAttributeNotConform.set_target_from_instance):
            self.bytesFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAttributeNotConform.targetId == 55
            assert self.bytesFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.bytesFileAttributeNotConform.targetClassId == 12
            assert self.bytesFileAttributeNotConform.targetClassCode == 0x120
            assert self.bytesFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.bytesFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.bytesFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileAttributeNotConform.targetId == 55
            assert self.bytesFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.bytesFileAttributeNotConform.lock()
        assert self.bytesFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.bytesFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileAttributeNotConform.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileAttributeNotConform.targetFilePath == "data/updated.bin"
        assert self.bytesFileAttributeNotConform.targetFileName == "updated.bin"
        assert self.bytesFileAttributeNotConform.targetFileSize == 88
        assert self.bytesFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileAttributeNotConform.targetId == 43
        assert self.bytesFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileAttributeNotConform, attrName, new=badValue):
                assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesFileAttributeNotConform.to_dict() == {}
                assert str(self.bytesFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileAttributeNotConform)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.bytesFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.bytesFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.bytesFileAttributeNotConform.to_dict()
        checksum = self.bytesFileAttributeNotConform.checksum

        assert self.bytesFileAttributeNotConform.update(False) == False
        assert self.bytesFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.bytesFileAttributeNotConform.from_dict(False) == False

        with patch.object(FileAttributeNotConform, 'from_dict', return_value=False):
            assert self.bytesFileAttributeNotConform.from_dict(data) == False

        with patch.object(FileAttributeNotConform, 'to_dict', return_value=False):
            assert self.bytesFileAttributeNotConform.to_dict() == {}

        assert self.bytesFileAttributeNotConform.checksum == checksum

        self.bytesFileAttributeNotConform.lock()
        checksum = self.bytesFileAttributeNotConform.checksum
        assert self.bytesFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.bytesFileAttributeNotConform.from_dict(data) == False
        assert self.bytesFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of bytes file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file attribute not conform error_identity",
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
                BytesFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                BytesFileAttributeNotConform.__init_from_json__(instance.to_json()),
                BytesFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileAttributeNotConform, FileEvent)
        assert isinstance(self.bytesFileAttributeNotConform, FileError)
        assert isinstance(self.bytesFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.bytesFileAttributeNotConform, BytesFileEvent)
        assert isinstance(self.bytesFileAttributeNotConform, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileAttributeNotConform.set_target_from_file, self.bytesFileAttributeNotConform.set_target_from_instance):
            self.bytesFileAttributeNotConform.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesFileAttributeNotConform.targetBytesIsAnalyzed == True
            assert self.bytesFileAttributeNotConform.targetBytesFormat == "png"
            assert self.bytesFileAttributeNotConform.targetBytesIsBinary == True

            checksum = self.bytesFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileAttributeNotConform.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileAttributeNotConform()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileAttributeNotConform(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileAttributeNotConform, attrName, newValue)
            assert getattr(self.bytesFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileAttributeNotConform, attrName, badValue)

            assert getattr(self.bytesFileAttributeNotConform, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileAttributeNotConform, attrName)
            assert getattr(self.bytesFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False
            assert self.bytesFileAttributeNotConform.to_dict() == {}
            assert str(self.bytesFileAttributeNotConform) == "class not conform"

            setattr(self.bytesFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.bytesFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileAttributeNotConform.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileAttributeNotConform.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileAttributeNotConform
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileAttributeNotConform.to_dict()
        checksum = self.bytesFileAttributeNotConform.checksum

        assert self.bytesFileAttributeNotConform.update("not_a_dict") == False
        assert self.bytesFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.bytesFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.bytesFileAttributeNotConform.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAttributeNotConform.checksum == checksum

        with mock.patch.object(FileAttributeNotConform, "to_dict", return_value=False):
            assert self.bytesFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(FileAttributeNotConform, "from_dict", return_value=False):
            assert self.bytesFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(FileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.bytesFileAttributeNotConform.check_attributes_conformity() == False

        self.bytesFileAttributeNotConform.lock()
        assert self.bytesFileAttributeNotConform.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAttributeNotConform.from_dict(data) == False
