"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileStateError import *

class Test_bytesConfigFileStateError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileStateError

            attribute:
                bytesConfigFileStateError: class to test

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
        self.bytesConfigFileStateError = BytesConfigFileStateError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="bytesConfigFileStateError",
            event="bytes config file state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileStateError, BytesConfigFileStateError)
        assert isinstance(self.bytesConfigFileStateError, ClassStateError)
        assert isinstance(self.bytesConfigFileStateError, ClassStateEvent)
        assert isinstance(self.bytesConfigFileStateError, ClassError)
        assert isinstance(self.bytesConfigFileStateError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileStateError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateError, ClassEvent)
        assert isinstance(self.bytesConfigFileStateError, Error)
        assert isinstance(self.bytesConfigFileStateError, Event)
        assert isinstance(self.bytesConfigFileStateError, MainClass)
        assert isinstance(self.bytesConfigFileStateError, Exception)

        assert self.bytesConfigFileStateError.id == 1
        assert self.bytesConfigFileStateError.stateName == "readOnly"
        assert self.bytesConfigFileStateError.oldState == "True"
        assert self.bytesConfigFileStateError.newState == "False"
        assert self.bytesConfigFileStateError.targetId == 42
        assert self.bytesConfigFileStateError.eventType == "bytesConfigFileStateError"
        assert self.bytesConfigFileStateError.event == "bytes config file state error"
        assert self.bytesConfigFileStateError.classType == "BytesConfigFileStateError"
        assert self.bytesConfigFileStateError.className == "BytesConfigFileStateError"
        assert self.bytesConfigFileStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "bytes config file state error"
        assert defaultErr.classType == "BytesConfigFileStateError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesConfigFileStateError(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileStateError.to_dict()
        createdError = BytesConfigFileStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileStateError.to_json()
        createdError = BytesConfigFileStateError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileStateError.to_bytes()
        createdError = BytesConfigFileStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileStateError.set_target_from_file, self.bytesConfigFileStateError.set_target_from_instance):
            self.bytesConfigFileStateError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateError.targetId == 55
            assert self.bytesConfigFileStateError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateError.targetClassName == "CustomFile"
            assert self.bytesConfigFileStateError.targetClassId == 12
            assert self.bytesConfigFileStateError.targetClassCode == 0x120
            assert self.bytesConfigFileStateError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileStateError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileStateError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileStateError.targetId == 55
            assert self.bytesConfigFileStateError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileStateError.lock()
        assert self.bytesConfigFileStateError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileStateError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileStateError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileStateError.update({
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
        assert self.bytesConfigFileStateError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileStateError.targetFileName == "updated.bin"
        assert self.bytesConfigFileStateError.targetFileSize == 88
        assert self.bytesConfigFileStateError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileStateError.targetId == 43
        assert self.bytesConfigFileStateError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileStateError, attrName, new=badValue):
                assert self.bytesConfigFileStateError.check_attributes_conformity() == False
                assert self.bytesConfigFileStateError.to_dict() == {}
                assert str(self.bytesConfigFileStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStateError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileStateError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileStateError.to_dict()
        checksum = self.bytesConfigFileStateError.checksum

        assert self.bytesConfigFileStateError.update(False) == False
        assert self.bytesConfigFileStateError.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileStateError.from_dict(False) == False
        assert self.bytesConfigFileStateError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileStateError, 'from_dict', return_value=False):
            assert self.bytesConfigFileStateError.from_dict(data) == False

        with patch.object(BytesFileStateError, 'to_dict', return_value=False):
            assert self.bytesConfigFileStateError.to_dict() == {}

        assert self.bytesConfigFileStateError.checksum == checksum

        self.bytesConfigFileStateError.lock()
        checksum = self.bytesConfigFileStateError.checksum
        assert self.bytesConfigFileStateError.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileStateError.from_dict(data) == False
        assert self.bytesConfigFileStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateError_identity",
            event="bytes config file state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateError_identity",
            description="instance of bytes config file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file state error of the core_identity",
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
                BytesConfigFileStateError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileStateError.__init_from_json__(instance.to_json()),
                BytesConfigFileStateError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileStateError, FileEvent)
        assert isinstance(self.bytesConfigFileStateError, FileError)
        assert isinstance(self.bytesConfigFileStateError, FileStateError)
        assert isinstance(self.bytesConfigFileStateError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileStateError, BytesFileError)
        assert isinstance(self.bytesConfigFileStateError, BytesFileStateError)
        assert isinstance(self.bytesConfigFileStateError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateError, ConfigFileError)
        assert isinstance(self.bytesConfigFileStateError, ConfigFileStateError)
        assert isinstance(self.bytesConfigFileStateError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStateError.set_target_from_file, self.bytesConfigFileStateError.set_target_from_instance):
            self.bytesConfigFileStateError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileStateError.targetBytesFormat == "png"
            assert self.bytesConfigFileStateError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileStateError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileStateError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateError, attrName, newValue)
            assert getattr(self.bytesConfigFileStateError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateError, attrName, badValue)

            assert getattr(self.bytesConfigFileStateError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateError, attrName)
            assert getattr(self.bytesConfigFileStateError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateError.check_attributes_conformity() == False
            assert self.bytesConfigFileStateError.to_dict() == {}
            assert str(self.bytesConfigFileStateError) == "class not conform"

            setattr(self.bytesConfigFileStateError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileStateError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileStateError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateError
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

        for setTarget in (self.bytesConfigFileStateError.set_target_from_file, self.bytesConfigFileStateError.set_target_from_instance):
            self.bytesConfigFileStateError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateError.targetConfigIsValid == True
            assert self.bytesConfigFileStateError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileStateError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileStateError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileStateError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateError, attrName, newValue)
            assert getattr(self.bytesConfigFileStateError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateError, attrName, badValue)

            assert getattr(self.bytesConfigFileStateError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateError, attrName)
            assert getattr(self.bytesConfigFileStateError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateError.check_attributes_conformity() == False
            assert self.bytesConfigFileStateError.to_dict() == {}
            assert str(self.bytesConfigFileStateError) == "class not conform"

            setattr(self.bytesConfigFileStateError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileStateError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileStateError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileStateError.to_dict()
        checksum = self.bytesConfigFileStateError.checksum

        assert self.bytesConfigFileStateError.update("not_a_dict") == False
        assert self.bytesConfigFileStateError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileStateError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileStateError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateError.checksum == checksum

        with mock.patch.object(BytesFileStateError, "to_dict", return_value=False):
            assert self.bytesConfigFileStateError.to_dict() == {}
        with mock.patch.object(BytesFileStateError, "from_dict", return_value=False):
            assert self.bytesConfigFileStateError.from_dict(data) == False
        with mock.patch.object(BytesFileStateError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileStateError.check_attributes_conformity() == False

        self.bytesConfigFileStateError.lock()
        assert self.bytesConfigFileStateError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateError.from_dict(data) == False