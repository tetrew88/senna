"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileExpiredError import *

class Test_bytesConfigFileExpiredError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileExpiredError

            attribute:
                bytesConfigFileExpiredError: class to test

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
        self.bytesConfigFileExpiredError = BytesConfigFileExpiredError(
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
            event="bytes config file expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=410,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileExpiredError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileExpiredError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileExpiredError)
        assert isinstance(self.bytesConfigFileExpiredError, FileLifeCycleError)
        assert isinstance(self.bytesConfigFileExpiredError, ClassLifeCycleError)
        assert isinstance(self.bytesConfigFileExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpiredError, ClassError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpiredError, ClassEvent)
        assert isinstance(self.bytesConfigFileExpiredError, Error)
        assert isinstance(self.bytesConfigFileExpiredError, Event)
        assert isinstance(self.bytesConfigFileExpiredError, MainClass)
        assert isinstance(self.bytesConfigFileExpiredError, Exception)

        assert self.bytesConfigFileExpiredError.id == 1
        assert self.bytesConfigFileExpiredError.targetId == 42
        assert self.bytesConfigFileExpiredError.eventType == "bytesConfigFileLifeCycleError"
        assert self.bytesConfigFileExpiredError.event == "bytes config file expired error"
        assert self.bytesConfigFileExpiredError.eventCode == 410
        assert self.bytesConfigFileExpiredError.classType == "BytesConfigFileExpiredError"
        assert self.bytesConfigFileExpiredError.className == "BytesConfigFileExpiredError"
        assert self.bytesConfigFileExpiredError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileExpiredError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileLifeCycleError"
        assert defaultErr.event == "bytes config file expired error"
        assert defaultErr.eventCode == 410
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileExpiredError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileExpiredError):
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
            BytesConfigFileExpiredError(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileExpiredError.to_dict()
        createdError = BytesConfigFileExpiredError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileExpiredError)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpiredError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileExpiredError.to_json()
        createdError = BytesConfigFileExpiredError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileExpiredError)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpiredError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileExpiredError.to_bytes()
        createdError = BytesConfigFileExpiredError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileExpiredError)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpiredError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileExpiredError.set_target_from_file, self.bytesConfigFileExpiredError.set_target_from_instance):
            self.bytesConfigFileExpiredError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpiredError.targetId == 55
            assert self.bytesConfigFileExpiredError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpiredError.targetClassName == "CustomFile"
            assert self.bytesConfigFileExpiredError.targetClassId == 12
            assert self.bytesConfigFileExpiredError.targetClassCode == 0x120
            assert self.bytesConfigFileExpiredError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpiredError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileExpiredError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileExpiredError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileExpiredError.targetId == 55
            assert self.bytesConfigFileExpiredError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileExpiredError.lock()
        assert self.bytesConfigFileExpiredError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileExpiredError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileExpiredError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileExpiredError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileExpiredError.update({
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
        assert self.bytesConfigFileExpiredError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileExpiredError.targetFileName == "updated.bin"
        assert self.bytesConfigFileExpiredError.targetFileSize == 88
        assert self.bytesConfigFileExpiredError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileExpiredError.targetId == 43
        assert self.bytesConfigFileExpiredError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileExpiredError(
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
            event="bytes config file expired error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=411,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileExpiredError_identity",
            description="instance of bytes config file expired error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpiredError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file expired error_identity",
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
                BytesConfigFileExpiredError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileExpiredError.__init_from_json__(instance.to_json()),
                BytesConfigFileExpiredError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileExpiredError, FileEvent)
        assert isinstance(self.bytesConfigFileExpiredError, FileError)
        assert isinstance(self.bytesConfigFileExpiredError, FileLifeCycleError)
        assert isinstance(self.bytesConfigFileExpiredError, FileExpiredError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileExpiredError, BytesFileError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesFileLifeCycleError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesFileExpiredError)
        assert isinstance(self.bytesConfigFileExpiredError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpiredError, ConfigFileError)
        assert isinstance(self.bytesConfigFileExpiredError, ConfigFileLifeCycleError)
        assert isinstance(self.bytesConfigFileExpiredError, ConfigFileExpiredError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileExpiredError, BytesConfigFileLifeCycleError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileExpiredError.set_target_from_file, self.bytesConfigFileExpiredError.set_target_from_instance):
            self.bytesConfigFileExpiredError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpiredError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpiredError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpiredError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileExpiredError.targetBytesFormat == "png"
            assert self.bytesConfigFileExpiredError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileExpiredError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileExpiredError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileExpiredError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileExpiredError, attrName, newValue)
            assert getattr(self.bytesConfigFileExpiredError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileExpiredError, attrName, badValue)

            assert getattr(self.bytesConfigFileExpiredError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileExpiredError, attrName)
            assert getattr(self.bytesConfigFileExpiredError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileExpiredError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileExpiredError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileExpiredError.check_attributes_conformity() == False
            assert self.bytesConfigFileExpiredError.to_dict() == {}
            assert str(self.bytesConfigFileExpiredError) == "class not conform"

            setattr(self.bytesConfigFileExpiredError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileExpiredError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileExpiredError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileExpiredError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileExpiredError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileExpiredError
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

        for setTarget in (self.bytesConfigFileExpiredError.set_target_from_file, self.bytesConfigFileExpiredError.set_target_from_instance):
            self.bytesConfigFileExpiredError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpiredError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpiredError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpiredError.targetConfigIsValid == True
            assert self.bytesConfigFileExpiredError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileExpiredError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileExpiredError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileExpiredError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileExpiredError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileExpiredError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileExpiredError, attrName, newValue)
            assert getattr(self.bytesConfigFileExpiredError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileExpiredError, attrName, badValue)

            assert getattr(self.bytesConfigFileExpiredError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileExpiredError, attrName)
            assert getattr(self.bytesConfigFileExpiredError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileExpiredError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileExpiredError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileExpiredError.check_attributes_conformity() == False
            assert self.bytesConfigFileExpiredError.to_dict() == {}
            assert str(self.bytesConfigFileExpiredError) == "class not conform"

            setattr(self.bytesConfigFileExpiredError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileExpiredError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileExpiredError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileExpiredError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileExpiredError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileExpiredError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileExpiredError.to_dict()
        checksum = self.bytesConfigFileExpiredError.checksum

        assert self.bytesConfigFileExpiredError.update("not_a_dict") == False
        assert self.bytesConfigFileExpiredError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileExpiredError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileExpiredError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileExpiredError.checksum == checksum

        with mock.patch.object(BytesFileExpiredError, "to_dict", return_value=False):
            assert self.bytesConfigFileExpiredError.to_dict() == {}
        with mock.patch.object(BytesFileExpiredError, "from_dict", return_value=False):
            assert self.bytesConfigFileExpiredError.from_dict(data) == False
        with mock.patch.object(BytesFileExpiredError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileExpiredError.check_attributes_conformity() == False

        self.bytesConfigFileExpiredError.lock()
        assert self.bytesConfigFileExpiredError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileExpiredError.from_dict(data) == False