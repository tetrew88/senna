"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileLockedError import *

class Test_bytesConfigFileLockedError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileLockedError

            attribute:
                bytesConfigFileLockedError: class to test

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
        self.bytesConfigFileLockedError = BytesConfigFileLockedError(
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
            event="bytes config file locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileLockedError)
        assert isinstance(self.bytesConfigFileLockedError, FileStateError)
        assert isinstance(self.bytesConfigFileLockedError, ClassStateError)
        assert isinstance(self.bytesConfigFileLockedError, ClassStateEvent)
        assert isinstance(self.bytesConfigFileLockedError, ClassError)
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLockedError, ClassEvent)
        assert isinstance(self.bytesConfigFileLockedError, Error)
        assert isinstance(self.bytesConfigFileLockedError, Event)
        assert isinstance(self.bytesConfigFileLockedError, MainClass)
        assert isinstance(self.bytesConfigFileLockedError, Exception)

        assert self.bytesConfigFileLockedError.id == 1
        assert self.bytesConfigFileLockedError.stateName == "readOnly"
        assert self.bytesConfigFileLockedError.oldState == "True"
        assert self.bytesConfigFileLockedError.newState == "False"
        assert self.bytesConfigFileLockedError.targetId == 42
        assert self.bytesConfigFileLockedError.eventType == "bytesConfigFileStateError"
        assert self.bytesConfigFileLockedError.event == "bytes config file locked error"
        assert self.bytesConfigFileLockedError.eventCode == 423
        assert self.bytesConfigFileLockedError.classType == "BytesConfigFileLockedError"
        assert self.bytesConfigFileLockedError.className == "BytesConfigFileLockedError"
        assert self.bytesConfigFileLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "bytes config file locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileLockedError):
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
            BytesConfigFileLockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileLockedError.to_dict()
        createdError = BytesConfigFileLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileLockedError.to_json()
        createdError = BytesConfigFileLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileLockedError.to_bytes()
        createdError = BytesConfigFileLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileLockedError.set_target_from_file, self.bytesConfigFileLockedError.set_target_from_instance):
            self.bytesConfigFileLockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLockedError.targetId == 55
            assert self.bytesConfigFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLockedError.targetClassName == "CustomFile"
            assert self.bytesConfigFileLockedError.targetClassId == 12
            assert self.bytesConfigFileLockedError.targetClassCode == 0x120
            assert self.bytesConfigFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLockedError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileLockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileLockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileLockedError.targetId == 55
            assert self.bytesConfigFileLockedError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileLockedError.lock()
        assert self.bytesConfigFileLockedError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileLockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileLockedError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileLockedError.update({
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
        assert self.bytesConfigFileLockedError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileLockedError.targetFileName == "updated.bin"
        assert self.bytesConfigFileLockedError.targetFileSize == 88
        assert self.bytesConfigFileLockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileLockedError.targetId == 43
        assert self.bytesConfigFileLockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileLockedError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="bytes config file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of bytes config file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file locked error_identity",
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
                BytesConfigFileLockedError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileLockedError.__init_from_json__(instance.to_json()),
                BytesConfigFileLockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileLockedError, FileEvent)
        assert isinstance(self.bytesConfigFileLockedError, FileError)
        assert isinstance(self.bytesConfigFileLockedError, FileStateError)
        assert isinstance(self.bytesConfigFileLockedError, FileLockedError)
        assert isinstance(self.bytesConfigFileLockedError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileLockedError, BytesFileError)
        assert isinstance(self.bytesConfigFileLockedError, BytesFileStateError)
        assert isinstance(self.bytesConfigFileLockedError, BytesFileLockedError)
        assert isinstance(self.bytesConfigFileLockedError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileLockedError, ConfigFileError)
        assert isinstance(self.bytesConfigFileLockedError, ConfigFileStateError)
        assert isinstance(self.bytesConfigFileLockedError, ConfigFileLockedError)
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileLockedError, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileLockedError.set_target_from_file, self.bytesConfigFileLockedError.set_target_from_instance):
            self.bytesConfigFileLockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLockedError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileLockedError.targetBytesFormat == "png"
            assert self.bytesConfigFileLockedError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileLockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLockedError, attrName, newValue)
            assert getattr(self.bytesConfigFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLockedError, attrName, badValue)

            assert getattr(self.bytesConfigFileLockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLockedError, attrName)
            assert getattr(self.bytesConfigFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLockedError.check_attributes_conformity() == False
            assert self.bytesConfigFileLockedError.to_dict() == {}
            assert str(self.bytesConfigFileLockedError) == "class not conform"

            setattr(self.bytesConfigFileLockedError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileLockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileLockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLockedError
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

        for setTarget in (self.bytesConfigFileLockedError.set_target_from_file, self.bytesConfigFileLockedError.set_target_from_instance):
            self.bytesConfigFileLockedError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLockedError.targetConfigIsValid == True
            assert self.bytesConfigFileLockedError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileLockedError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLockedError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileLockedError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLockedError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLockedError, attrName, newValue)
            assert getattr(self.bytesConfigFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLockedError, attrName, badValue)

            assert getattr(self.bytesConfigFileLockedError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLockedError, attrName)
            assert getattr(self.bytesConfigFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLockedError.check_attributes_conformity() == False
            assert self.bytesConfigFileLockedError.to_dict() == {}
            assert str(self.bytesConfigFileLockedError) == "class not conform"

            setattr(self.bytesConfigFileLockedError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLockedError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileLockedError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileLockedError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLockedError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileLockedError.to_dict()
        checksum = self.bytesConfigFileLockedError.checksum

        assert self.bytesConfigFileLockedError.update("not_a_dict") == False
        assert self.bytesConfigFileLockedError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileLockedError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileLockedError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLockedError.checksum == checksum

        with mock.patch.object(BytesFileLockedError, "to_dict", return_value=False):
            assert self.bytesConfigFileLockedError.to_dict() == {}
        with mock.patch.object(BytesFileLockedError, "from_dict", return_value=False):
            assert self.bytesConfigFileLockedError.from_dict(data) == False
        with mock.patch.object(BytesFileLockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileLockedError.check_attributes_conformity() == False

        self.bytesConfigFileLockedError.lock()
        assert self.bytesConfigFileLockedError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLockedError.from_dict(data) == False