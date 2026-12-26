"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedActivateBytesConfigFile import *

class Test_failedActivateBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedActivateBytesConfigFile

            attribute:
                failedActivateBytesConfigFile: class to test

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
        self.failedActivateBytesConfigFile = FailedActivateBytesConfigFile(
            id=1,
            stateName="isActive",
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
            event="failed activate bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateBytesConfigFile, FailedActivateBytesConfigFile)
        assert isinstance(self.failedActivateBytesConfigFile, FileStateError)
        assert isinstance(self.failedActivateBytesConfigFile, ClassStateError)
        assert isinstance(self.failedActivateBytesConfigFile, ClassStateEvent)
        assert isinstance(self.failedActivateBytesConfigFile, ClassError)
        assert isinstance(self.failedActivateBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedActivateBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedActivateBytesConfigFile, ClassEvent)
        assert isinstance(self.failedActivateBytesConfigFile, Error)
        assert isinstance(self.failedActivateBytesConfigFile, Event)
        assert isinstance(self.failedActivateBytesConfigFile, MainClass)
        assert isinstance(self.failedActivateBytesConfigFile, Exception)

        assert self.failedActivateBytesConfigFile.id == 1
        assert self.failedActivateBytesConfigFile.stateName == "isActive"
        assert self.failedActivateBytesConfigFile.oldState == "False"
        assert self.failedActivateBytesConfigFile.newState == "True"
        assert self.failedActivateBytesConfigFile.targetId == 42
        assert self.failedActivateBytesConfigFile.eventType == "bytesConfigFileStateError"
        assert self.failedActivateBytesConfigFile.event == "failed activate bytes config file"
        assert self.failedActivateBytesConfigFile.eventCode == 500
        assert self.failedActivateBytesConfigFile.classType == "FailedActivateBytesConfigFile"
        assert self.failedActivateBytesConfigFile.className == "FailedActivateBytesConfigFile"
        assert self.failedActivateBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "failed activate bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateBytesConfigFile):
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
            FailedActivateBytesConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateBytesConfigFile.to_dict()
        createdError = FailedActivateBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateBytesConfigFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateBytesConfigFile.to_json()
        createdError = FailedActivateBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateBytesConfigFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateBytesConfigFile.to_bytes()
        createdError = FailedActivateBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateBytesConfigFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedActivateBytesConfigFile.set_target_from_file, self.failedActivateBytesConfigFile.set_target_from_instance):
            self.failedActivateBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedActivateBytesConfigFile.targetId == 55
            assert self.failedActivateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedActivateBytesConfigFile.targetClassId == 12
            assert self.failedActivateBytesConfigFile.targetClassCode == 0x120
            assert self.failedActivateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedActivateBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedActivateBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedActivateBytesConfigFile.targetId == 55
            assert self.failedActivateBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedActivateBytesConfigFile.lock()
        assert self.failedActivateBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedActivateBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedActivateBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedActivateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedActivateBytesConfigFile.update({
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
        assert self.failedActivateBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedActivateBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedActivateBytesConfigFile.targetFileSize == 88
        assert self.failedActivateBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedActivateBytesConfigFile.targetId == 43
        assert self.failedActivateBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateBytesConfigFile(
            stateName="isActive_identity",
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
            event="failed activate file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateFile_identity",
            description="instance of failed activate bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate bytes config file error_identity",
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
                FailedActivateBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedActivateBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedActivateBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedActivateBytesConfigFile, FileEvent)
        assert isinstance(self.failedActivateBytesConfigFile, FileError)
        assert isinstance(self.failedActivateBytesConfigFile, FileStateError)
        assert isinstance(self.failedActivateBytesConfigFile, FailedActivateFile)
        assert isinstance(self.failedActivateBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedActivateBytesConfigFile, BytesFileError)
        assert isinstance(self.failedActivateBytesConfigFile, BytesFileStateError)
        assert isinstance(self.failedActivateBytesConfigFile, FailedActivateBytesFile)
        assert isinstance(self.failedActivateBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedActivateBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedActivateBytesConfigFile, ConfigFileStateError)
        assert isinstance(self.failedActivateBytesConfigFile, FailedActivateConfigFile)
        assert isinstance(self.failedActivateBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedActivateBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedActivateBytesConfigFile, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedActivateBytesConfigFile.set_target_from_file, self.failedActivateBytesConfigFile.set_target_from_instance):
            self.failedActivateBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedActivateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedActivateBytesConfigFile.targetBytesFormat == "png"
            assert self.failedActivateBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedActivateBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedActivateBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedActivateBytesConfigFile, attrName, newValue)
            assert getattr(self.failedActivateBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateBytesConfigFile, attrName, badValue)

            assert getattr(self.failedActivateBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedActivateBytesConfigFile, attrName)
            assert getattr(self.failedActivateBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateBytesConfigFile.check_attributes_conformity() == False
            assert self.failedActivateBytesConfigFile.to_dict() == {}
            assert str(self.failedActivateBytesConfigFile) == "class not conform"

            setattr(self.failedActivateBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedActivateBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedActivateBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedActivateBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedActivateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateBytesConfigFile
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

        for setTarget in (self.failedActivateBytesConfigFile.set_target_from_file, self.failedActivateBytesConfigFile.set_target_from_instance):
            self.failedActivateBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedActivateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateBytesConfigFile.targetConfigIsValid == True
            assert self.failedActivateBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedActivateBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedActivateBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedActivateBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedActivateBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedActivateBytesConfigFile, attrName, newValue)
            assert getattr(self.failedActivateBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateBytesConfigFile, attrName, badValue)

            assert getattr(self.failedActivateBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedActivateBytesConfigFile, attrName)
            assert getattr(self.failedActivateBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateBytesConfigFile.check_attributes_conformity() == False
            assert self.failedActivateBytesConfigFile.to_dict() == {}
            assert str(self.failedActivateBytesConfigFile) == "class not conform"

            setattr(self.failedActivateBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedActivateBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedActivateBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedActivateBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedActivateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedActivateBytesConfigFile.to_dict()
        checksum = self.failedActivateBytesConfigFile.checksum

        assert self.failedActivateBytesConfigFile.update("not_a_dict") == False
        assert self.failedActivateBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedActivateBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedActivateBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedActivateBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedActivateBytesFile, "to_dict", return_value=False):
            assert self.failedActivateBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedActivateBytesFile, "from_dict", return_value=False):
            assert self.failedActivateBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedActivateBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedActivateBytesConfigFile.check_attributes_conformity() == False

        self.failedActivateBytesConfigFile.lock()
        assert self.failedActivateBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedActivateBytesConfigFile.from_dict(data) == False