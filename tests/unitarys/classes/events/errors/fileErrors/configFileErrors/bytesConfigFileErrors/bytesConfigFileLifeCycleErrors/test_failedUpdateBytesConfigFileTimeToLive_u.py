"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFileTimeToLive import *

class Test_failedUpdateBytesConfigFileTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileTimeToLive

            attribute:
                failedUpdateBytesConfigFileTimeToLive: class to test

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
        self.failedUpdateBytesConfigFileTimeToLive = FailedUpdateBytesConfigFileTimeToLive(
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
            event="failed update bytes config file time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FailedUpdateBytesConfigFileTimeToLive)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, Error)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, Event)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, Exception)

        assert self.failedUpdateBytesConfigFileTimeToLive.id == 1
        assert self.failedUpdateBytesConfigFileTimeToLive.targetId == 42
        assert self.failedUpdateBytesConfigFileTimeToLive.eventType == "bytesConfigFileLifeCycleError"
        assert self.failedUpdateBytesConfigFileTimeToLive.event == "failed update bytes config file time to live"
        assert self.failedUpdateBytesConfigFileTimeToLive.eventCode == 500
        assert self.failedUpdateBytesConfigFileTimeToLive.classType == "FailedUpdateBytesConfigFileTimeToLive"
        assert self.failedUpdateBytesConfigFileTimeToLive.className == "FailedUpdateBytesConfigFileTimeToLive"
        assert self.failedUpdateBytesConfigFileTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileLifeCycleError"
        assert defaultErr.event == "failed update bytes config file time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileTimeToLive):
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
            FailedUpdateBytesConfigFileTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileTimeToLive.to_dict()
        createdError = FailedUpdateBytesConfigFileTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileTimeToLive.to_json()
        createdError = FailedUpdateBytesConfigFileTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileTimeToLive.to_bytes()
        createdError = FailedUpdateBytesConfigFileTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileTimeToLive)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFileTimeToLive.set_target_from_file, self.failedUpdateBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateBytesConfigFileTimeToLive.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTimeToLive.targetId == 55
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassId == 12
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFileTimeToLive.targetId == 55
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFileTimeToLive.lock()
        assert self.failedUpdateBytesConfigFileTimeToLive.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileTimeToLive.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileTimeToLive.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileTimeToLive.update({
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
        assert self.failedUpdateBytesConfigFileTimeToLive.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileTimeToLive.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileTimeToLive.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileTimeToLive.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileTimeToLive.targetId == 43
        assert self.failedUpdateBytesConfigFileTimeToLive.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileTimeToLive(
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
            event="failed update bytes config file time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTimeToLive_identity",
            description="instance of failed update bytes config file time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file time to live error_identity",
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
                FailedUpdateBytesConfigFileTimeToLive.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileTimeToLive.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileTimeToLive.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FileLifeCycleError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FailedUpdateFileTimeToLive)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesFileLifeCycleError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FailedUpdateBytesFileTimeToLive)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, ConfigFileLifeCycleError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, FailedUpdateConfigFileTimeToLive)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileTimeToLive, BytesConfigFileLifeCycleError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileTimeToLive.set_target_from_file, self.failedUpdateBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateBytesConfigFileTimeToLive.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTimeToLive.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileTimeToLive.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileTimeToLive.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileTimeToLive.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileTimeToLive()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileTimeToLive) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileTimeToLive.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileTimeToLive.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileTimeToLive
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

        for setTarget in (self.failedUpdateBytesConfigFileTimeToLive.set_target_from_file, self.failedUpdateBytesConfigFileTimeToLive.set_target_from_instance):
            self.failedUpdateBytesConfigFileTimeToLive.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileTimeToLive.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileTimeToLive.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileTimeToLive.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileTimeToLive.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileTimeToLive.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileTimeToLive.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileTimeToLive.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileTimeToLive()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileTimeToLive(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileTimeToLive, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileTimeToLive, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileTimeToLive, attrName)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileTimeToLive, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileTimeToLive, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileTimeToLive.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileTimeToLive) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileTimeToLive, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileTimeToLive.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileTimeToLive.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileTimeToLive.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileTimeToLive
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFileTimeToLive.to_dict()
        checksum = self.failedUpdateBytesConfigFileTimeToLive.checksum

        assert self.failedUpdateBytesConfigFileTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileTimeToLive.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileTimeToLive.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileTimeToLive.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileTimeToLive, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileTimeToLive.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileTimeToLive, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileTimeToLive.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileTimeToLive, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileTimeToLive.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileTimeToLive.lock()
        assert self.failedUpdateBytesConfigFileTimeToLive.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileTimeToLive.from_dict(data) == False