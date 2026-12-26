"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileReadability import *

class Test_failedCheckBytesConfigFileReadability_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileReadability

            attribute:
                failedCheckBytesConfigFileReadability: class to test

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
        self.failedCheckBytesConfigFileReadability = FailedCheckBytesConfigFileReadability(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="bytesConfigFileInformationError",
            event="failed check bytes config file readability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesConfigFileReadability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesConfigFileReadability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileReadabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesConfigFileReadability, FailedCheckBytesConfigFileReadability)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ClassAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ClassError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ClassEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, Error)
        assert isinstance(self.failedCheckBytesConfigFileReadability, Event)
        assert isinstance(self.failedCheckBytesConfigFileReadability, MainClass)
        assert isinstance(self.failedCheckBytesConfigFileReadability, Exception)

        assert self.failedCheckBytesConfigFileReadability.id == 1
        assert self.failedCheckBytesConfigFileReadability.accessorName == "testAccessor"
        assert self.failedCheckBytesConfigFileReadability.accessType == "check"
        assert self.failedCheckBytesConfigFileReadability.targetId == 42
        assert self.failedCheckBytesConfigFileReadability.eventType == "bytesConfigFileInformationError"
        assert self.failedCheckBytesConfigFileReadability.event == "failed check bytes config file readability"
        assert self.failedCheckBytesConfigFileReadability.eventCode == 500
        assert self.failedCheckBytesConfigFileReadability.classType == "FailedCheckBytesConfigFileReadability"
        assert self.failedCheckBytesConfigFileReadability.className == "FailedCheckBytesConfigFileReadability"
        assert self.failedCheckBytesConfigFileReadability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesConfigFileReadability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed check bytes config file readability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesConfigFileReadability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesConfigFileReadability):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedCheckBytesConfigFileReadability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesConfigFileReadability.to_dict()
        createdError = FailedCheckBytesConfigFileReadability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileReadability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesConfigFileReadability.to_json()
        createdError = FailedCheckBytesConfigFileReadability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileReadability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesConfigFileReadability.to_bytes()
        createdError = FailedCheckBytesConfigFileReadability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesConfigFileReadability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileReadability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesConfigFileReadability.set_target_from_file, self.failedCheckBytesConfigFileReadability.set_target_from_instance):
            self.failedCheckBytesConfigFileReadability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileReadability.targetId == 55
            assert self.failedCheckBytesConfigFileReadability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileReadability.targetClassName == "CustomFile"
            assert self.failedCheckBytesConfigFileReadability.targetClassId == 12
            assert self.failedCheckBytesConfigFileReadability.targetClassCode == 0x120
            assert self.failedCheckBytesConfigFileReadability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileReadability.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesConfigFileReadability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesConfigFileReadability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesConfigFileReadability.targetId == 55
            assert self.failedCheckBytesConfigFileReadability.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesConfigFileReadability.lock()
        assert self.failedCheckBytesConfigFileReadability.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesConfigFileReadability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesConfigFileReadability.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesConfigFileReadability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesConfigFileReadability.update({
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
        assert self.failedCheckBytesConfigFileReadability.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesConfigFileReadability.targetFileName == "updated.bin"
        assert self.failedCheckBytesConfigFileReadability.targetFileSize == 88
        assert self.failedCheckBytesConfigFileReadability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesConfigFileReadability.targetId == 43
        assert self.failedCheckBytesConfigFileReadability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesConfigFileReadability(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check bytes config file readability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileReadability_identity",
            description="instance of failed check bytes config file readability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileReadability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes config file readability error_identity",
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
                FailedCheckBytesConfigFileReadability.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesConfigFileReadability.__init_from_json__(instance.to_json()),
                FailedCheckBytesConfigFileReadability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FailedCheckFileReadability)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesFileError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesFileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FailedCheckBytesFileReadability)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ConfigFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, ConfigFileInformationError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, FailedCheckConfigFileReadability)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileAccessError)
        assert isinstance(self.failedCheckBytesConfigFileReadability, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesConfigFileReadability.set_target_from_file, self.failedCheckBytesConfigFileReadability.set_target_from_instance):
            self.failedCheckBytesConfigFileReadability.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileReadability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileReadability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileReadability.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesConfigFileReadability.targetBytesFormat == "png"
            assert self.failedCheckBytesConfigFileReadability.targetBytesIsBinary == True

            checksum = self.failedCheckBytesConfigFileReadability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileReadability.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesConfigFileReadability()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileReadability, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileReadability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileReadability, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileReadability, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileReadability, attrName)
            assert getattr(self.failedCheckBytesConfigFileReadability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileReadability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileReadability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileReadability.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileReadability.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileReadability) == "class not conform"

            setattr(self.failedCheckBytesConfigFileReadability, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileReadability.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileReadability.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesConfigFileReadability.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesConfigFileReadability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileReadability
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

        for setTarget in (self.failedCheckBytesConfigFileReadability.set_target_from_file, self.failedCheckBytesConfigFileReadability.set_target_from_instance):
            self.failedCheckBytesConfigFileReadability.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileReadability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileReadability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileReadability.targetConfigIsValid == True
            assert self.failedCheckBytesConfigFileReadability.targetConfigFormat == "bytes"
            assert self.failedCheckBytesConfigFileReadability.targetConfigIsComplete == True

            checksum = self.failedCheckBytesConfigFileReadability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileReadability.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckBytesConfigFileReadability()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileReadability(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileReadability, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileReadability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileReadability, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileReadability, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileReadability, attrName)
            assert getattr(self.failedCheckBytesConfigFileReadability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileReadability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileReadability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileReadability.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileReadability.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileReadability) == "class not conform"

            setattr(self.failedCheckBytesConfigFileReadability, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileReadability.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileReadability.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckBytesConfigFileReadability.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckBytesConfigFileReadability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileReadability
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckBytesConfigFileReadability.to_dict()
        checksum = self.failedCheckBytesConfigFileReadability.checksum

        assert self.failedCheckBytesConfigFileReadability.update("not_a_dict") == False
        assert self.failedCheckBytesConfigFileReadability.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesConfigFileReadability.from_dict("not_a_dict") == False
        assert self.failedCheckBytesConfigFileReadability.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileReadability.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileReadability, "to_dict", return_value=False):
            assert self.failedCheckBytesConfigFileReadability.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileReadability, "from_dict", return_value=False):
            assert self.failedCheckBytesConfigFileReadability.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileReadability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesConfigFileReadability.check_attributes_conformity() == False

        self.failedCheckBytesConfigFileReadability.lock()
        assert self.failedCheckBytesConfigFileReadability.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileReadability.from_dict(data) == False