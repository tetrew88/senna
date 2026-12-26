"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedCheckBytesConfigFileConformity import *

class Test_failedCheckBytesConfigFileConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileConformity

            attribute:
                failedCheckBytesConfigFileConformity: class to test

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
        self.failedCheckBytesConfigFileConformity = FailedCheckBytesConfigFileConformity(
            id=1,
            stateName="isConform",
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
            event="failed check bytes config file conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesConfigFileConformity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesConfigFileConformity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileConformityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesConfigFileConformity, FailedCheckBytesConfigFileConformity)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FileStateError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ClassStateError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ClassStateEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ClassError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ClassEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, Error)
        assert isinstance(self.failedCheckBytesConfigFileConformity, Event)
        assert isinstance(self.failedCheckBytesConfigFileConformity, MainClass)
        assert isinstance(self.failedCheckBytesConfigFileConformity, Exception)

        assert self.failedCheckBytesConfigFileConformity.id == 1
        assert self.failedCheckBytesConfigFileConformity.stateName == "isConform"
        assert self.failedCheckBytesConfigFileConformity.oldState == "False"
        assert self.failedCheckBytesConfigFileConformity.newState == "True"
        assert self.failedCheckBytesConfigFileConformity.targetId == 42
        assert self.failedCheckBytesConfigFileConformity.eventType == "bytesConfigFileStateError"
        assert self.failedCheckBytesConfigFileConformity.event == "failed check bytes config file conformity"
        assert self.failedCheckBytesConfigFileConformity.eventCode == 500
        assert self.failedCheckBytesConfigFileConformity.classType == "FailedCheckBytesConfigFileConformity"
        assert self.failedCheckBytesConfigFileConformity.className == "FailedCheckBytesConfigFileConformity"
        assert self.failedCheckBytesConfigFileConformity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesConfigFileConformity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isConform"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "failed check bytes config file conformity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesConfigFileConformity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesConfigFileConformity):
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
            FailedCheckBytesConfigFileConformity(stateName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(oldState=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(newState=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesConfigFileConformity.to_dict()
        createdError = FailedCheckBytesConfigFileConformity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesConfigFileConformity)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isConform"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileConformity.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesConfigFileConformity.to_json()
        createdError = FailedCheckBytesConfigFileConformity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesConfigFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileConformity.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesConfigFileConformity.to_bytes()
        createdError = FailedCheckBytesConfigFileConformity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesConfigFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesConfigFileConformity.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesConfigFileConformity.set_target_from_file, self.failedCheckBytesConfigFileConformity.set_target_from_instance):
            self.failedCheckBytesConfigFileConformity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileConformity.targetId == 55
            assert self.failedCheckBytesConfigFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileConformity.targetClassName == "CustomFile"
            assert self.failedCheckBytesConfigFileConformity.targetClassId == 12
            assert self.failedCheckBytesConfigFileConformity.targetClassCode == 0x120
            assert self.failedCheckBytesConfigFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileConformity.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesConfigFileConformity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesConfigFileConformity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesConfigFileConformity.targetId == 55
            assert self.failedCheckBytesConfigFileConformity.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesConfigFileConformity.lock()
        assert self.failedCheckBytesConfigFileConformity.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesConfigFileConformity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesConfigFileConformity.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesConfigFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesConfigFileConformity.update({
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
        assert self.failedCheckBytesConfigFileConformity.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesConfigFileConformity.targetFileName == "updated.bin"
        assert self.failedCheckBytesConfigFileConformity.targetFileSize == 88
        assert self.failedCheckBytesConfigFileConformity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesConfigFileConformity.targetId == 43
        assert self.failedCheckBytesConfigFileConformity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesConfigFileConformity(
            stateName="isConform_identity",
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
            event="failed check bytes config file conformity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileConformity_identity",
            description="instance of failed check bytes config file conformity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileConformity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes config file conformity error_identity",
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
                FailedCheckBytesConfigFileConformity.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesConfigFileConformity.__init_from_json__(instance.to_json()),
                FailedCheckBytesConfigFileConformity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesConfigFileConformity, FileEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FileError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FileStateError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FailedCheckFileConformity)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesFileError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesFileStateError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FailedCheckBytesFileConformity)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, ConfigFileStateError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, FailedCheckConfigFileConformity)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesConfigFileEvent)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesConfigFileError)
        assert isinstance(self.failedCheckBytesConfigFileConformity, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesConfigFileConformity.set_target_from_file, self.failedCheckBytesConfigFileConformity.set_target_from_instance):
            self.failedCheckBytesConfigFileConformity.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileConformity.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesConfigFileConformity.targetBytesFormat == "png"
            assert self.failedCheckBytesConfigFileConformity.targetBytesIsBinary == True

            checksum = self.failedCheckBytesConfigFileConformity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileConformity.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesConfigFileConformity()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileConformity, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileConformity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileConformity, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileConformity, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileConformity, attrName)
            assert getattr(self.failedCheckBytesConfigFileConformity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileConformity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileConformity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileConformity.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileConformity.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileConformity) == "class not conform"

            setattr(self.failedCheckBytesConfigFileConformity, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileConformity.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileConformity.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesConfigFileConformity.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesConfigFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileConformity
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

        for setTarget in (self.failedCheckBytesConfigFileConformity.set_target_from_file, self.failedCheckBytesConfigFileConformity.set_target_from_instance):
            self.failedCheckBytesConfigFileConformity.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesConfigFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesConfigFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesConfigFileConformity.targetConfigIsValid == True
            assert self.failedCheckBytesConfigFileConformity.targetConfigFormat == "bytes"
            assert self.failedCheckBytesConfigFileConformity.targetConfigIsComplete == True

            checksum = self.failedCheckBytesConfigFileConformity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesConfigFileConformity.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckBytesConfigFileConformity()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesConfigFileConformity(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesConfigFileConformity, attrName, newValue)
            assert getattr(self.failedCheckBytesConfigFileConformity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesConfigFileConformity, attrName, badValue)

            assert getattr(self.failedCheckBytesConfigFileConformity, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesConfigFileConformity, attrName)
            assert getattr(self.failedCheckBytesConfigFileConformity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesConfigFileConformity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesConfigFileConformity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesConfigFileConformity.check_attributes_conformity() == False
            assert self.failedCheckBytesConfigFileConformity.to_dict() == {}
            assert str(self.failedCheckBytesConfigFileConformity) == "class not conform"

            setattr(self.failedCheckBytesConfigFileConformity, f"_{attrName}", goodValue)
            assert self.failedCheckBytesConfigFileConformity.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckBytesConfigFileConformity.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckBytesConfigFileConformity.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckBytesConfigFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesConfigFileConformity
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckBytesConfigFileConformity.to_dict()
        checksum = self.failedCheckBytesConfigFileConformity.checksum

        assert self.failedCheckBytesConfigFileConformity.update("not_a_dict") == False
        assert self.failedCheckBytesConfigFileConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesConfigFileConformity.from_dict("not_a_dict") == False
        assert self.failedCheckBytesConfigFileConformity.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileConformity.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileConformity, "to_dict", return_value=False):
            assert self.failedCheckBytesConfigFileConformity.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileConformity, "from_dict", return_value=False):
            assert self.failedCheckBytesConfigFileConformity.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileConformity, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesConfigFileConformity.check_attributes_conformity() == False

        self.failedCheckBytesConfigFileConformity.lock()
        assert self.failedCheckBytesConfigFileConformity.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckBytesConfigFileConformity.from_dict(data) == False