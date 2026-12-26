"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedResetBytesConfigFileTimeToLive import *

class Test_failedResetBytesConfigFileTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetBytesConfigFileTimeToLive

            attribute:
                failedResetBytesConfigFileTimeToLive: class to test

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
        self.failedResetBytesConfigFileTimeToLive = FailedResetBytesConfigFileTimeToLive(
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
            eventType="bytesConfigFileLifeCycleError",
            event="failed reset bytes config file time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedResetBytesConfigFileTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedResetBytesConfigFileTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedResetFileTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FailedResetBytesConfigFileTimeToLive)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ClassError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesConfigFileError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesConfigFileEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ClassEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, Error)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, Event)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, MainClass)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, Exception)

        assert self.failedResetBytesConfigFileTimeToLive.id == 1
        assert self.failedResetBytesConfigFileTimeToLive.targetId == 42
        assert self.failedResetBytesConfigFileTimeToLive.eventType == "bytesConfigFileLifeCycleError"
        assert self.failedResetBytesConfigFileTimeToLive.event == "failed reset bytes config file time to live"
        assert self.failedResetBytesConfigFileTimeToLive.eventCode == 500
        assert self.failedResetBytesConfigFileTimeToLive.classType == "FailedResetBytesConfigFileTimeToLive"
        assert self.failedResetBytesConfigFileTimeToLive.className == "FailedResetBytesConfigFileTimeToLive"
        assert self.failedResetBytesConfigFileTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedResetBytesConfigFileTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileLifeCycleError"
        assert defaultErr.event == "failed reset bytes config file time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedResetBytesConfigFileTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedResetBytesConfigFileTimeToLive):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedResetBytesConfigFileTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedResetBytesConfigFileTimeToLive.to_dict()
        createdError = FailedResetBytesConfigFileTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedResetBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetBytesConfigFileTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedResetBytesConfigFileTimeToLive.to_json()
        createdError = FailedResetBytesConfigFileTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedResetBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetBytesConfigFileTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedResetBytesConfigFileTimeToLive.to_bytes()
        createdError = FailedResetBytesConfigFileTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedResetBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetBytesConfigFileTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedResetBytesConfigFileTimeToLive.set_target_from_file, self.failedResetBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedResetBytesConfigFileTimeToLive.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedResetBytesConfigFileTimeToLive.targetId == 55
            assert self.failedResetBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetBytesConfigFileTimeToLive.targetClassName == "CustomFile"
            assert self.failedResetBytesConfigFileTimeToLive.targetClassId == 12
            assert self.failedResetBytesConfigFileTimeToLive.targetClassCode == 0x120
            assert self.failedResetBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetBytesConfigFileTimeToLive.targetFileName == sourceFile.fileName
            assert self.failedResetBytesConfigFileTimeToLive.targetFileSize == sourceFile.fileSize
            assert self.failedResetBytesConfigFileTimeToLive.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedResetBytesConfigFileTimeToLive.targetId == 55
            assert self.failedResetBytesConfigFileTimeToLive.targetFileSize == sourceFile.fileSize

        self.failedResetBytesConfigFileTimeToLive.lock()
        assert self.failedResetBytesConfigFileTimeToLive.set_target_from_file(sourceFile) == False
        assert self.failedResetBytesConfigFileTimeToLive.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedResetBytesConfigFileTimeToLive.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedResetBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedResetBytesConfigFileTimeToLive.update({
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
        assert self.failedResetBytesConfigFileTimeToLive.targetFilePath == "data/updated.bin"
        assert self.failedResetBytesConfigFileTimeToLive.targetFileName == "updated.bin"
        assert self.failedResetBytesConfigFileTimeToLive.targetFileSize == 88
        assert self.failedResetBytesConfigFileTimeToLive.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedResetBytesConfigFileTimeToLive.targetId == 43
        assert self.failedResetBytesConfigFileTimeToLive.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedResetBytesConfigFileTimeToLive(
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
            eventType="fileLifeCycleError_identity",
            event="failed reset bytes config file time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedResetFileTimeToLive_identity",
            description="instance of failed reset bytes config file time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedResetFileTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed reset bytes config file time to live error_identity",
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
                FailedResetBytesConfigFileTimeToLive.__init_from_dict__(instance.to_dict()),
                FailedResetBytesConfigFileTimeToLive.__init_from_json__(instance.to_json()),
                FailedResetBytesConfigFileTimeToLive.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FileEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FileError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FailedResetFileTimeToLive)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesFileEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesFileError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesFileLifeCycleError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FailedResetBytesFileTimeToLive)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ConfigFileEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ConfigFileError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, ConfigFileLifeCycleError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, FailedResetConfigFileTimeToLive)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesConfigFileEvent)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesConfigFileError)
        assert isinstance(self.failedResetBytesConfigFileTimeToLive, BytesConfigFileLifeCycleError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedResetBytesConfigFileTimeToLive.set_target_from_file, self.failedResetBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedResetBytesConfigFileTimeToLive.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedResetBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetBytesConfigFileTimeToLive.targetBytesIsAnalyzed == True
            assert self.failedResetBytesConfigFileTimeToLive.targetBytesFormat == "png"
            assert self.failedResetBytesConfigFileTimeToLive.targetBytesIsBinary == True

            checksum = self.failedResetBytesConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedResetBytesConfigFileTimeToLive.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedResetBytesConfigFileTimeToLive()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedResetBytesConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetBytesConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedResetBytesConfigFileTimeToLive, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedResetBytesConfigFileTimeToLive, attrName)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedResetBytesConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedResetBytesConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedResetBytesConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedResetBytesConfigFileTimeToLive) == "class not conform"

            setattr(self.failedResetBytesConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedResetBytesConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedResetBytesConfigFileTimeToLive.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedResetBytesConfigFileTimeToLive.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedResetBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedResetBytesConfigFileTimeToLive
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

        for setTarget in (self.failedResetBytesConfigFileTimeToLive.set_target_from_file, self.failedResetBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedResetBytesConfigFileTimeToLive.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedResetBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedResetBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedResetBytesConfigFileTimeToLive.targetConfigIsValid == True
            assert self.failedResetBytesConfigFileTimeToLive.targetConfigFormat == "bytes"
            assert self.failedResetBytesConfigFileTimeToLive.targetConfigIsComplete == True

            checksum = self.failedResetBytesConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedResetBytesConfigFileTimeToLive.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedResetBytesConfigFileTimeToLive()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedResetBytesConfigFileTimeToLive(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedResetBytesConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetBytesConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedResetBytesConfigFileTimeToLive, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedResetBytesConfigFileTimeToLive, attrName)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedResetBytesConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedResetBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedResetBytesConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedResetBytesConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedResetBytesConfigFileTimeToLive) == "class not conform"

            setattr(self.failedResetBytesConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedResetBytesConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedResetBytesConfigFileTimeToLive.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedResetBytesConfigFileTimeToLive.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedResetBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedResetBytesConfigFileTimeToLive
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedResetBytesConfigFileTimeToLive.to_dict()
        checksum = self.failedResetBytesConfigFileTimeToLive.checksum

        assert self.failedResetBytesConfigFileTimeToLive.update("not_a_dict") == False
        assert self.failedResetBytesConfigFileTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetBytesConfigFileTimeToLive.from_dict("not_a_dict") == False
        assert self.failedResetBytesConfigFileTimeToLive.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedResetBytesConfigFileTimeToLive.checksum == checksum

        with mock.patch.object(FailedResetBytesFileTimeToLive, "to_dict", return_value=False):
            assert self.failedResetBytesConfigFileTimeToLive.to_dict() == {}
        with mock.patch.object(FailedResetBytesFileTimeToLive, "from_dict", return_value=False):
            assert self.failedResetBytesConfigFileTimeToLive.from_dict(data) == False
        with mock.patch.object(FailedResetBytesFileTimeToLive, "check_attributes_conformity", return_value=False):
            assert self.failedResetBytesConfigFileTimeToLive.check_attributes_conformity() == False

        self.failedResetBytesConfigFileTimeToLive.lock()
        assert self.failedResetBytesConfigFileTimeToLive.update({"targetConfigIsValid": False}) == False
        assert self.failedResetBytesConfigFileTimeToLive.from_dict(data) == False