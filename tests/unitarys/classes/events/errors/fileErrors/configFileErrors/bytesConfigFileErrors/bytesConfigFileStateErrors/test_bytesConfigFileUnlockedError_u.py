"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileUnlockedError import *

class Test_bytesConfigFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileUnlockedError

            attribute:
                bytesConfigFileUnlockedError: class to test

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
        self.bytesConfigFileUnlockedError = BytesConfigFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            event="bytes config file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileUnlockedError)
        assert isinstance(self.bytesConfigFileUnlockedError, FileStateError)
        assert isinstance(self.bytesConfigFileUnlockedError, ClassStateError)
        assert isinstance(self.bytesConfigFileUnlockedError, ClassStateEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, ClassError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, ClassEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, Error)
        assert isinstance(self.bytesConfigFileUnlockedError, Event)
        assert isinstance(self.bytesConfigFileUnlockedError, MainClass)
        assert isinstance(self.bytesConfigFileUnlockedError, Exception)

        assert self.bytesConfigFileUnlockedError.id == 1
        assert self.bytesConfigFileUnlockedError.stateName == "readOnly"
        assert self.bytesConfigFileUnlockedError.oldState == "False"
        assert self.bytesConfigFileUnlockedError.newState == "True"
        assert self.bytesConfigFileUnlockedError.targetId == 42
        assert self.bytesConfigFileUnlockedError.eventType == "bytesConfigFileStateError"
        assert self.bytesConfigFileUnlockedError.event == "bytes config file unlocked error"
        assert self.bytesConfigFileUnlockedError.eventCode == 409
        assert self.bytesConfigFileUnlockedError.classType == "BytesConfigFileUnlockedError"
        assert self.bytesConfigFileUnlockedError.className == "BytesConfigFileUnlockedError"
        assert self.bytesConfigFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "bytes config file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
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
            BytesConfigFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileUnlockedError.to_dict()
        createdError = BytesConfigFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileUnlockedError.to_json()
        createdError = BytesConfigFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileUnlockedError.to_bytes()
        createdError = BytesConfigFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileUnlockedError.set_target_from_file, self.bytesConfigFileUnlockedError.set_target_from_instance):
            self.bytesConfigFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlockedError.targetId == 55
            assert self.bytesConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlockedError.targetClassName == "CustomFile"
            assert self.bytesConfigFileUnlockedError.targetClassId == 12
            assert self.bytesConfigFileUnlockedError.targetClassCode == 0x120
            assert self.bytesConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileUnlockedError.targetId == 55
            assert self.bytesConfigFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileUnlockedError.lock()
        assert self.bytesConfigFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileUnlockedError.update({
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
        assert self.bytesConfigFileUnlockedError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileUnlockedError.targetFileName == "updated.bin"
        assert self.bytesConfigFileUnlockedError.targetFileSize == 88
        assert self.bytesConfigFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileUnlockedError.targetId == 43
        assert self.bytesConfigFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="bytes config file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of bytes config file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file unlocked error_identity",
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
                BytesConfigFileUnlockedError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileUnlockedError.__init_from_json__(instance.to_json()),
                BytesConfigFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileUnlockedError, FileEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, FileError)
        assert isinstance(self.bytesConfigFileUnlockedError, FileStateError)
        assert isinstance(self.bytesConfigFileUnlockedError, FileUnlockedError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesFileError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesFileStateError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesFileUnlockedError)
        assert isinstance(self.bytesConfigFileUnlockedError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, ConfigFileError)
        assert isinstance(self.bytesConfigFileUnlockedError, ConfigFileStateError)
        assert isinstance(self.bytesConfigFileUnlockedError, ConfigFileUnlockedError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileUnlockedError, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileUnlockedError.set_target_from_file, self.bytesConfigFileUnlockedError.set_target_from_instance):
            self.bytesConfigFileUnlockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlockedError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileUnlockedError.targetBytesFormat == "png"
            assert self.bytesConfigFileUnlockedError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUnlockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileUnlockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUnlockedError, attrName, newValue)
            assert getattr(self.bytesConfigFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUnlockedError, attrName, badValue)

            assert getattr(self.bytesConfigFileUnlockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUnlockedError, attrName)
            assert getattr(self.bytesConfigFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUnlockedError.check_attributes_conformity() == False
            assert self.bytesConfigFileUnlockedError.to_dict() == {}
            assert str(self.bytesConfigFileUnlockedError) == "class not conform"

            setattr(self.bytesConfigFileUnlockedError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUnlockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileUnlockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileUnlockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUnlockedError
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

        for setTarget in (self.bytesConfigFileUnlockedError.set_target_from_file, self.bytesConfigFileUnlockedError.set_target_from_instance):
            self.bytesConfigFileUnlockedError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlockedError.targetConfigIsValid == True
            assert self.bytesConfigFileUnlockedError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileUnlockedError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUnlockedError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileUnlockedError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlockedError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUnlockedError, attrName, newValue)
            assert getattr(self.bytesConfigFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUnlockedError, attrName, badValue)

            assert getattr(self.bytesConfigFileUnlockedError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUnlockedError, attrName)
            assert getattr(self.bytesConfigFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUnlockedError.check_attributes_conformity() == False
            assert self.bytesConfigFileUnlockedError.to_dict() == {}
            assert str(self.bytesConfigFileUnlockedError) == "class not conform"

            setattr(self.bytesConfigFileUnlockedError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUnlockedError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileUnlockedError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileUnlockedError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUnlockedError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileUnlockedError.to_dict()
        checksum = self.bytesConfigFileUnlockedError.checksum

        assert self.bytesConfigFileUnlockedError.update("not_a_dict") == False
        assert self.bytesConfigFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileUnlockedError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileUnlockedError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUnlockedError.checksum == checksum

        with mock.patch.object(BytesFileUnlockedError, "to_dict", return_value=False):
            assert self.bytesConfigFileUnlockedError.to_dict() == {}
        with mock.patch.object(BytesFileUnlockedError, "from_dict", return_value=False):
            assert self.bytesConfigFileUnlockedError.from_dict(data) == False
        with mock.patch.object(BytesFileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileUnlockedError.check_attributes_conformity() == False

        self.bytesConfigFileUnlockedError.lock()
        assert self.bytesConfigFileUnlockedError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUnlockedError.from_dict(data) == False