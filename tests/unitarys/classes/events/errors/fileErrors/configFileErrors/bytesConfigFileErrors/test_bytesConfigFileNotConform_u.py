"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileNotConform import *

class Test_bytesConfigFileNotConform_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileNotConform

            attribute:
                bytesConfigFileNotConform: class to test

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
        self.bytesConfigFileNotConform = BytesConfigFileNotConform(
            id=1,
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
            event="bytes config file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileNotConform",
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
        assert isinstance(self.bytesConfigFileNotConform, BytesConfigFileNotConform)
        assert isinstance(self.bytesConfigFileNotConform, ClassNotConform)
        assert isinstance(self.bytesConfigFileNotConform, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileNotConform, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileNotConform, ClassError)
        assert isinstance(self.bytesConfigFileNotConform, ClassEvent)
        assert isinstance(self.bytesConfigFileNotConform, Error)
        assert isinstance(self.bytesConfigFileNotConform, Event)
        assert isinstance(self.bytesConfigFileNotConform, MainClass)
        assert isinstance(self.bytesConfigFileNotConform, Exception)

        assert self.bytesConfigFileNotConform.id == 1
        assert self.bytesConfigFileNotConform.targetId == 42
        assert self.bytesConfigFileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileNotConform.eventType == "bytesConfigFileError"
        assert self.bytesConfigFileNotConform.event == "bytes config file not conform"
        assert self.bytesConfigFileNotConform.eventCode == 422
        assert self.bytesConfigFileNotConform.classType == "BytesConfigFileNotConform"
        assert self.bytesConfigFileNotConform.className == "BytesConfigFileNotConform"
        assert self.bytesConfigFileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileError"
        assert defaultErr.event == "bytes config file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "BytesConfigFileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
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
            BytesConfigFileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileNotConform.to_dict()
        createdError = BytesConfigFileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.event == "bytes config file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileNotConform.to_json()
        createdError = BytesConfigFileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileNotConform.to_bytes()
        createdError = BytesConfigFileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.eventType == "bytesConfigFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileNotConform.set_target_from_file, self.bytesConfigFileNotConform.set_target_from_instance):
            self.bytesConfigFileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileNotConform.targetId == 55
            assert self.bytesConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileNotConform.targetClassName == "CustomFile"
            assert self.bytesConfigFileNotConform.targetClassId == 12
            assert self.bytesConfigFileNotConform.targetClassCode == 0x120
            assert self.bytesConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileNotConform.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileNotConform.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileNotConform.targetId == 55
            assert self.bytesConfigFileNotConform.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileNotConform.lock()
        assert self.bytesConfigFileNotConform.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileNotConform.update({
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
        assert self.bytesConfigFileNotConform.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileNotConform.targetFileName == "updated.bin"
        assert self.bytesConfigFileNotConform.targetFileSize == 88
        assert self.bytesConfigFileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileNotConform.targetId == 43
        assert self.bytesConfigFileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileNotConform, attrName, new=badValue):
                assert self.bytesConfigFileNotConform.check_attributes_conformity() == False
                assert self.bytesConfigFileNotConform.to_dict() == {}
                assert str(self.bytesConfigFileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileNotConform)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileNotConform.to_dict()
        checksum = self.bytesConfigFileNotConform.checksum

        assert self.bytesConfigFileNotConform.update(False) == False
        assert self.bytesConfigFileNotConform.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileNotConform.from_dict(False) == False
        assert self.bytesConfigFileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileNotConform, 'from_dict', return_value=False):
            assert self.bytesConfigFileNotConform.from_dict(data) == False

        with patch.object(BytesFileNotConform, 'to_dict', return_value=False):
            assert self.bytesConfigFileNotConform.to_dict() == {}

        assert self.bytesConfigFileNotConform.checksum == checksum

        self.bytesConfigFileNotConform.lock()
        checksum = self.bytesConfigFileNotConform.checksum
        assert self.bytesConfigFileNotConform.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileNotConform.from_dict(data) == False
        assert self.bytesConfigFileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileNotConform(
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
            event="bytes config file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of bytes config file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file not conform error_identity",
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
                BytesConfigFileNotConform.__init_from_dict__(instance.to_dict()),
                BytesConfigFileNotConform.__init_from_json__(instance.to_json()),
                BytesConfigFileNotConform.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileNotConform, FileEvent)
        assert isinstance(self.bytesConfigFileNotConform, FileError)
        assert isinstance(self.bytesConfigFileNotConform, FileNotConform)
        assert isinstance(self.bytesConfigFileNotConform, BytesFileEvent)
        assert isinstance(self.bytesConfigFileNotConform, BytesFileError)
        assert isinstance(self.bytesConfigFileNotConform, BytesFileNotConform)
        assert isinstance(self.bytesConfigFileNotConform, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileNotConform, ConfigFileError)
        assert isinstance(self.bytesConfigFileNotConform, ConfigFileNotConform)
        assert isinstance(self.bytesConfigFileNotConform, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileNotConform, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileNotConform.set_target_from_file, self.bytesConfigFileNotConform.set_target_from_instance):
            self.bytesConfigFileNotConform.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileNotConform.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileNotConform.targetBytesFormat == "png"
            assert self.bytesConfigFileNotConform.targetBytesIsBinary == True

            checksum = self.bytesConfigFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileNotConform.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileNotConform()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileNotConform, attrName, newValue)
            assert getattr(self.bytesConfigFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileNotConform, attrName, badValue)

            assert getattr(self.bytesConfigFileNotConform, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileNotConform, attrName)
            assert getattr(self.bytesConfigFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == False
            assert self.bytesConfigFileNotConform.to_dict() == {}
            assert str(self.bytesConfigFileNotConform) == "class not conform"

            setattr(self.bytesConfigFileNotConform, f"_{attrName}", goodValue)
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileNotConform.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileNotConform.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileNotConform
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

        for setTarget in (self.bytesConfigFileNotConform.set_target_from_file, self.bytesConfigFileNotConform.set_target_from_instance):
            self.bytesConfigFileNotConform.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileNotConform.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileNotConform.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileNotConform.targetConfigIsValid == True
            assert self.bytesConfigFileNotConform.targetConfigFormat == "bytes"
            assert self.bytesConfigFileNotConform.targetConfigIsComplete == True

            checksum = self.bytesConfigFileNotConform.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileNotConform.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileNotConform()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileNotConform(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileNotConform, attrName, newValue)
            assert getattr(self.bytesConfigFileNotConform, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileNotConform, attrName, badValue)

            assert getattr(self.bytesConfigFileNotConform, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileNotConform, attrName)
            assert getattr(self.bytesConfigFileNotConform, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileNotConform, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileNotConform, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == False
            assert self.bytesConfigFileNotConform.to_dict() == {}
            assert str(self.bytesConfigFileNotConform) == "class not conform"

            setattr(self.bytesConfigFileNotConform, f"_{attrName}", goodValue)
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileNotConform.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileNotConform.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileNotConform
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileNotConform.to_dict()
        checksum = self.bytesConfigFileNotConform.checksum

        assert self.bytesConfigFileNotConform.update("not_a_dict") == False
        assert self.bytesConfigFileNotConform.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileNotConform.from_dict("not_a_dict") == False
        assert self.bytesConfigFileNotConform.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileNotConform.checksum == checksum

        with mock.patch.object(BytesFileNotConform, "to_dict", return_value=False):
            assert self.bytesConfigFileNotConform.to_dict() == {}
        with mock.patch.object(BytesFileNotConform, "from_dict", return_value=False):
            assert self.bytesConfigFileNotConform.from_dict(data) == False
        with mock.patch.object(BytesFileNotConform, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileNotConform.check_attributes_conformity() == False

        self.bytesConfigFileNotConform.lock()
        assert self.bytesConfigFileNotConform.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileNotConform.from_dict(data) == False