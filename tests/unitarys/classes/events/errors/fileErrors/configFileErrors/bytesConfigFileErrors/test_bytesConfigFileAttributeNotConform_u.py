"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAttributeNotConform import *

class Test_bytesConfigFileAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileAttributeNotConform

            attribute:
                bytesConfigFileAttributeNotConform: class to test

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
        self.bytesConfigFileAttributeNotConform = BytesConfigFileAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileError",
            event="bytes config file attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileAttributeNotConform",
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
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesConfigFileAttributeNotConform)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ClassError)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ClassEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, Error)
        assert isinstance(self.bytesConfigFileAttributeNotConform, Event)
        assert isinstance(self.bytesConfigFileAttributeNotConform, MainClass)
        assert isinstance(self.bytesConfigFileAttributeNotConform, Exception)

        assert self.bytesConfigFileAttributeNotConform.attributeName == "priority"
        assert self.bytesConfigFileAttributeNotConform.expectedType == "int"
        assert self.bytesConfigFileAttributeNotConform.eventType == "bytesConfigFileError"
        assert self.bytesConfigFileAttributeNotConform.eventCode == 422
        assert self.bytesConfigFileAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "bytesConfigFileError"
        assert defaultErr.event == "bytes config file attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesConfigFileAttributeNotConform.attributeName = "timeToLive"
        assert self.bytesConfigFileAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.bytesConfigFileAttributeNotConform.attributeName = 123

        self.bytesConfigFileAttributeNotConform.expectedType = "str"
        assert self.bytesConfigFileAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.bytesConfigFileAttributeNotConform.expectedType = 123

        self.bytesConfigFileAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.bytesConfigFileAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.bytesConfigFileAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileAttributeNotConform.to_dict()
        createdError = BytesConfigFileAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = BytesConfigFileAttributeNotConform.__init_from_json__(self.bytesConfigFileAttributeNotConform.to_json())
        assert isinstance(createdError, BytesConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = BytesConfigFileAttributeNotConform.__init_from_bytes__(self.bytesConfigFileAttributeNotConform.to_bytes())
        assert isinstance(createdError, BytesConfigFileAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.bytesConfigFileAttributeNotConform.check_attributeName_conformity() == True
        assert self.bytesConfigFileAttributeNotConform.check_expectedType_conformity() == True
        assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == True

        assert self.bytesConfigFileAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.bytesConfigFileAttributeNotConform.attributeName == "tags"
        assert self.bytesConfigFileAttributeNotConform.expectedType == "list"

        assert self.bytesConfigFileAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesConfigFileAttributeNotConform.subEvent == "parentUpdated"

        exported = self.bytesConfigFileAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = BytesConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesConfigFileAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.bytesConfigFileAttributeNotConform)
        self.bytesConfigFileAttributeNotConform._attributeName = 123
        assert self.bytesConfigFileAttributeNotConform.check_attributeName_conformity() == False
        assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False
        assert str(self.bytesConfigFileAttributeNotConform) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileAttributeNotConform.set_target_from_file, self.bytesConfigFileAttributeNotConform.set_target_from_instance):
            self.bytesConfigFileAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAttributeNotConform.targetId == 55
            assert self.bytesConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAttributeNotConform.targetClassName == "CustomFile"
            assert self.bytesConfigFileAttributeNotConform.targetClassId == 12
            assert self.bytesConfigFileAttributeNotConform.targetClassCode == 0x120
            assert self.bytesConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAttributeNotConform.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileAttributeNotConform.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileAttributeNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileAttributeNotConform.targetId == 55
            assert self.bytesConfigFileAttributeNotConform.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileAttributeNotConform.lock()
        assert self.bytesConfigFileAttributeNotConform.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileAttributeNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileAttributeNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileAttributeNotConform.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileAttributeNotConform.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileAttributeNotConform.targetFileName == "updated.bin"
        assert self.bytesConfigFileAttributeNotConform.targetFileSize == 88
        assert self.bytesConfigFileAttributeNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileAttributeNotConform.targetId == 43
        assert self.bytesConfigFileAttributeNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileAttributeNotConform, attrName, new=badValue):
                assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesConfigFileAttributeNotConform.to_dict() == {}
                assert str(self.bytesConfigFileAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileAttributeNotConform)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.bytesConfigFileAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.bytesConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False
                assert self.bytesConfigFileAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.bytesConfigFileAttributeNotConform.to_dict()
        checksum = self.bytesConfigFileAttributeNotConform.checksum

        assert self.bytesConfigFileAttributeNotConform.update(False) == False
        assert self.bytesConfigFileAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileAttributeNotConform.from_dict(False) == False

        with patch.object(BytesFileAttributeNotConform, 'from_dict', return_value=False):
            assert self.bytesConfigFileAttributeNotConform.from_dict(data) == False

        with patch.object(BytesFileAttributeNotConform, 'to_dict', return_value=False):
            assert self.bytesConfigFileAttributeNotConform.to_dict() == {}

        assert self.bytesConfigFileAttributeNotConform.checksum == checksum

        self.bytesConfigFileAttributeNotConform.lock()
        checksum = self.bytesConfigFileAttributeNotConform.checksum
        assert self.bytesConfigFileAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.bytesConfigFileAttributeNotConform.from_dict(data) == False
        assert self.bytesConfigFileAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of bytes config file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file attribute not conform error_identity",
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
                BytesConfigFileAttributeNotConform.__init_from_dict__(instance.to_dict()),
                BytesConfigFileAttributeNotConform.__init_from_json__(instance.to_json()),
                BytesConfigFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileAttributeNotConform, FileEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, FileError)
        assert isinstance(self.bytesConfigFileAttributeNotConform, FileAttributeNotConform)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesFileEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesFileError)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesFileAttributeNotConform)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ConfigFileError)
        assert isinstance(self.bytesConfigFileAttributeNotConform, ConfigFileAttributeNotConform)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileAttributeNotConform, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileAttributeNotConform.set_target_from_file, self.bytesConfigFileAttributeNotConform.set_target_from_instance):
            self.bytesConfigFileAttributeNotConform.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAttributeNotConform.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileAttributeNotConform.targetBytesFormat == "png"
            assert self.bytesConfigFileAttributeNotConform.targetBytesIsBinary == True

            checksum = self.bytesConfigFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAttributeNotConform.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileAttributeNotConform()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAttributeNotConform, attrName, newValue)
            assert getattr(self.bytesConfigFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAttributeNotConform, attrName, badValue)

            assert getattr(self.bytesConfigFileAttributeNotConform, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAttributeNotConform, attrName)
            assert getattr(self.bytesConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False
            assert self.bytesConfigFileAttributeNotConform.to_dict() == {}
            assert str(self.bytesConfigFileAttributeNotConform) == "class not conform"

            setattr(self.bytesConfigFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileAttributeNotConform.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileAttributeNotConform.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAttributeNotConform
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileAttributeNotConform.set_target_from_file, self.bytesConfigFileAttributeNotConform.set_target_from_instance):
            self.bytesConfigFileAttributeNotConform.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAttributeNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAttributeNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAttributeNotConform.targetConfigIsValid == True
            assert self.bytesConfigFileAttributeNotConform.targetConfigFormat == "bytes"
            assert self.bytesConfigFileAttributeNotConform.targetConfigIsComplete == True

            checksum = self.bytesConfigFileAttributeNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAttributeNotConform.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileAttributeNotConform()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAttributeNotConform(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAttributeNotConform, attrName, newValue)
            assert getattr(self.bytesConfigFileAttributeNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAttributeNotConform, attrName, badValue)

            assert getattr(self.bytesConfigFileAttributeNotConform, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAttributeNotConform, attrName)
            assert getattr(self.bytesConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAttributeNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAttributeNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False
            assert self.bytesConfigFileAttributeNotConform.to_dict() == {}
            assert str(self.bytesConfigFileAttributeNotConform) == "class not conform"

            setattr(self.bytesConfigFileAttributeNotConform, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileAttributeNotConform.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileAttributeNotConform.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAttributeNotConform
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileAttributeNotConform.to_dict()
        checksum = self.bytesConfigFileAttributeNotConform.checksum

        assert self.bytesConfigFileAttributeNotConform.update("not_a_dict") == False
        assert self.bytesConfigFileAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileAttributeNotConform.from_dict("not_a_dict") == False
        assert self.bytesConfigFileAttributeNotConform.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAttributeNotConform.checksum == checksum

        with mock.patch.object(BytesFileAttributeNotConform, "to_dict", return_value=False):
            assert self.bytesConfigFileAttributeNotConform.to_dict() == {}
        with mock.patch.object(BytesFileAttributeNotConform, "from_dict", return_value=False):
            assert self.bytesConfigFileAttributeNotConform.from_dict(data) == False
        with mock.patch.object(BytesFileAttributeNotConform, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileAttributeNotConform.check_attributes_conformity() == False

        self.bytesConfigFileAttributeNotConform.lock()
        assert self.bytesConfigFileAttributeNotConform.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAttributeNotConform.from_dict(data) == False