"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileIdentity import *

class Test_failedUpdateBytesConfigFileIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileIdentity

            attribute:
                failedUpdateBytesConfigFileIdentity: class to test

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
        self.failedUpdateBytesConfigFileIdentity = FailedUpdateBytesConfigFileIdentity(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            eventType="bytesConfigFileMetadataError",
            event="failed update bytes config file identity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileIdentity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileIdentity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileIdentityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FailedUpdateBytesConfigFileIdentity)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, Error)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, Event)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, Exception)

        assert self.failedUpdateBytesConfigFileIdentity.id == 1
        assert self.failedUpdateBytesConfigFileIdentity.metadataField == "identity"
        assert self.failedUpdateBytesConfigFileIdentity.modifiedKeys == ["className", "classCode"]
        assert self.failedUpdateBytesConfigFileIdentity.targetId == 42
        assert self.failedUpdateBytesConfigFileIdentity.eventType == "bytesConfigFileMetadataError"
        assert self.failedUpdateBytesConfigFileIdentity.event == "failed update bytes config file identity"
        assert self.failedUpdateBytesConfigFileIdentity.eventCode == 500
        assert self.failedUpdateBytesConfigFileIdentity.classType == "FailedUpdateBytesConfigFileIdentity"
        assert self.failedUpdateBytesConfigFileIdentity.className == "FailedUpdateBytesConfigFileIdentity"
        assert self.failedUpdateBytesConfigFileIdentity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileIdentity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "identity"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileMetadataError"
        assert defaultErr.event == "failed update bytes config file identity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileIdentity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileIdentity):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateBytesConfigFileIdentity(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileIdentity.to_dict()
        createdError = FailedUpdateBytesConfigFileIdentity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "identity"
        assert createdError.modifiedKeys == ["className", "classCode"]
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileIdentity.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileIdentity.to_json()
        createdError = FailedUpdateBytesConfigFileIdentity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileIdentity.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileIdentity.to_bytes()
        createdError = FailedUpdateBytesConfigFileIdentity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileIdentity.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFileIdentity.set_target_from_file, self.failedUpdateBytesConfigFileIdentity.set_target_from_instance):
            self.failedUpdateBytesConfigFileIdentity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileIdentity.targetId == 55
            assert self.failedUpdateBytesConfigFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileIdentity.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileIdentity.targetClassId == 12
            assert self.failedUpdateBytesConfigFileIdentity.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileIdentity.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileIdentity.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileIdentity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFileIdentity.targetId == 55
            assert self.failedUpdateBytesConfigFileIdentity.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFileIdentity.lock()
        assert self.failedUpdateBytesConfigFileIdentity.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileIdentity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileIdentity.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileIdentity.update({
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
        assert self.failedUpdateBytesConfigFileIdentity.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileIdentity.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileIdentity.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileIdentity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileIdentity.targetId == 43
        assert self.failedUpdateBytesConfigFileIdentity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileIdentity(
            metadataField="identity_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update bytes config file identity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileIdentity_identity",
            description="instance of failed update bytes config file identity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileIdentity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file identity error_identity",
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
                FailedUpdateBytesConfigFileIdentity.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileIdentity.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileIdentity.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FailedUpdateFileIdentity)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FailedUpdateBytesFileIdentity)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, FailedUpdateConfigFileIdentity)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileIdentity, BytesConfigFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileIdentity.set_target_from_file, self.failedUpdateBytesConfigFileIdentity.set_target_from_instance):
            self.failedUpdateBytesConfigFileIdentity.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileIdentity.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileIdentity.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileIdentity.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileIdentity.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileIdentity.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileIdentity()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileIdentity, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileIdentity, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileIdentity, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileIdentity, attrName)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileIdentity, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileIdentity.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileIdentity.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileIdentity) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileIdentity, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileIdentity.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileIdentity.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileIdentity.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileIdentity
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

        for setTarget in (self.failedUpdateBytesConfigFileIdentity.set_target_from_file, self.failedUpdateBytesConfigFileIdentity.set_target_from_instance):
            self.failedUpdateBytesConfigFileIdentity.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileIdentity.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileIdentity.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileIdentity.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileIdentity.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileIdentity.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileIdentity()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileIdentity(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileIdentity, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileIdentity, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileIdentity, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileIdentity, attrName)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileIdentity, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileIdentity, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileIdentity.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileIdentity.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileIdentity) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileIdentity, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileIdentity.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileIdentity.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileIdentity.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileIdentity
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFileIdentity.to_dict()
        checksum = self.failedUpdateBytesConfigFileIdentity.checksum

        assert self.failedUpdateBytesConfigFileIdentity.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileIdentity.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileIdentity.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileIdentity.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileIdentity, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileIdentity.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileIdentity, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileIdentity.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileIdentity, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileIdentity.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileIdentity.lock()
        assert self.failedUpdateBytesConfigFileIdentity.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileIdentity.from_dict(data) == False