"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFilePriority import *

class Test_failedChangeBytesConfigFilePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeBytesConfigFilePriority

            attribute:
                failedChangeBytesConfigFilePriority: class to test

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
        self.failedChangeBytesConfigFilePriority = FailedChangeBytesConfigFilePriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="failed change bytes config file priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeBytesConfigFilePriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeBytesConfigFilePriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFilePriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeBytesConfigFilePriority, FailedChangeBytesConfigFilePriority)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FileStateError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ClassStateError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ClassStateEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ClassError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesConfigFileError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesConfigFileEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ClassEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, Error)
        assert isinstance(self.failedChangeBytesConfigFilePriority, Event)
        assert isinstance(self.failedChangeBytesConfigFilePriority, MainClass)
        assert isinstance(self.failedChangeBytesConfigFilePriority, Exception)

        assert self.failedChangeBytesConfigFilePriority.id == 1
        assert self.failedChangeBytesConfigFilePriority.stateName == "priority"
        assert self.failedChangeBytesConfigFilePriority.oldState == "1"
        assert self.failedChangeBytesConfigFilePriority.newState == "3"
        assert self.failedChangeBytesConfigFilePriority.targetId == 42
        assert self.failedChangeBytesConfigFilePriority.eventType == "bytesConfigFileStateError"
        assert self.failedChangeBytesConfigFilePriority.event == "failed change bytes config file priority"
        assert self.failedChangeBytesConfigFilePriority.eventCode == 500
        assert self.failedChangeBytesConfigFilePriority.classType == "FailedChangeBytesConfigFilePriority"
        assert self.failedChangeBytesConfigFilePriority.className == "FailedChangeBytesConfigFilePriority"
        assert self.failedChangeBytesConfigFilePriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeBytesConfigFilePriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "failed change bytes config file priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeBytesConfigFilePriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeBytesConfigFilePriority):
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
            FailedChangeBytesConfigFilePriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeBytesConfigFilePriority.to_dict()
        createdError = FailedChangeBytesConfigFilePriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeBytesConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesConfigFilePriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeBytesConfigFilePriority.to_json()
        createdError = FailedChangeBytesConfigFilePriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeBytesConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesConfigFilePriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeBytesConfigFilePriority.to_bytes()
        createdError = FailedChangeBytesConfigFilePriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeBytesConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesConfigFilePriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeBytesConfigFilePriority.set_target_from_file, self.failedChangeBytesConfigFilePriority.set_target_from_instance):
            self.failedChangeBytesConfigFilePriority.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesConfigFilePriority.targetId == 55
            assert self.failedChangeBytesConfigFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesConfigFilePriority.targetClassName == "CustomFile"
            assert self.failedChangeBytesConfigFilePriority.targetClassId == 12
            assert self.failedChangeBytesConfigFilePriority.targetClassCode == 0x120
            assert self.failedChangeBytesConfigFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesConfigFilePriority.targetFileName == sourceFile.fileName
            assert self.failedChangeBytesConfigFilePriority.targetFileSize == sourceFile.fileSize
            assert self.failedChangeBytesConfigFilePriority.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeBytesConfigFilePriority.targetId == 55
            assert self.failedChangeBytesConfigFilePriority.targetFileSize == sourceFile.fileSize

        self.failedChangeBytesConfigFilePriority.lock()
        assert self.failedChangeBytesConfigFilePriority.set_target_from_file(sourceFile) == False
        assert self.failedChangeBytesConfigFilePriority.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeBytesConfigFilePriority.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeBytesConfigFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeBytesConfigFilePriority.update({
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
        assert self.failedChangeBytesConfigFilePriority.targetFilePath == "data/updated.bin"
        assert self.failedChangeBytesConfigFilePriority.targetFileName == "updated.bin"
        assert self.failedChangeBytesConfigFilePriority.targetFileSize == 88
        assert self.failedChangeBytesConfigFilePriority.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeBytesConfigFilePriority.targetId == 43
        assert self.failedChangeBytesConfigFilePriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeBytesConfigFilePriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="failed change bytes config file priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFilePriority_identity",
            description="instance of failed change bytes config file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFilePriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change bytes config file priority error_identity",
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
                FailedChangeBytesConfigFilePriority.__init_from_dict__(instance.to_dict()),
                FailedChangeBytesConfigFilePriority.__init_from_json__(instance.to_json()),
                FailedChangeBytesConfigFilePriority.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeBytesConfigFilePriority, FileEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FileError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FileStateError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FailedChangeFilePriority)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesFileEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesFileError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesFileStateError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FailedChangeBytesFilePriority)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ConfigFileEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ConfigFileError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, ConfigFileStateError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, FailedChangeConfigFilePriority)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesConfigFileEvent)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesConfigFileError)
        assert isinstance(self.failedChangeBytesConfigFilePriority, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedChangeBytesConfigFilePriority.set_target_from_file, self.failedChangeBytesConfigFilePriority.set_target_from_instance):
            self.failedChangeBytesConfigFilePriority.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesConfigFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesConfigFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesConfigFilePriority.targetBytesIsAnalyzed == True
            assert self.failedChangeBytesConfigFilePriority.targetBytesFormat == "png"
            assert self.failedChangeBytesConfigFilePriority.targetBytesIsBinary == True

            checksum = self.failedChangeBytesConfigFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeBytesConfigFilePriority.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedChangeBytesConfigFilePriority()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedChangeBytesConfigFilePriority, attrName, newValue)
            assert getattr(self.failedChangeBytesConfigFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeBytesConfigFilePriority, attrName, badValue)

            assert getattr(self.failedChangeBytesConfigFilePriority, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeBytesConfigFilePriority, attrName)
            assert getattr(self.failedChangeBytesConfigFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeBytesConfigFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeBytesConfigFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeBytesConfigFilePriority.check_attributes_conformity() == False
            assert self.failedChangeBytesConfigFilePriority.to_dict() == {}
            assert str(self.failedChangeBytesConfigFilePriority) == "class not conform"

            setattr(self.failedChangeBytesConfigFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeBytesConfigFilePriority.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedChangeBytesConfigFilePriority.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedChangeBytesConfigFilePriority.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedChangeBytesConfigFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeBytesConfigFilePriority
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

        for setTarget in (self.failedChangeBytesConfigFilePriority.set_target_from_file, self.failedChangeBytesConfigFilePriority.set_target_from_instance):
            self.failedChangeBytesConfigFilePriority.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesConfigFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesConfigFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesConfigFilePriority.targetConfigIsValid == True
            assert self.failedChangeBytesConfigFilePriority.targetConfigFormat == "bytes"
            assert self.failedChangeBytesConfigFilePriority.targetConfigIsComplete == True

            checksum = self.failedChangeBytesConfigFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeBytesConfigFilePriority.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedChangeBytesConfigFilePriority()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesConfigFilePriority(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedChangeBytesConfigFilePriority, attrName, newValue)
            assert getattr(self.failedChangeBytesConfigFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeBytesConfigFilePriority, attrName, badValue)

            assert getattr(self.failedChangeBytesConfigFilePriority, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeBytesConfigFilePriority, attrName)
            assert getattr(self.failedChangeBytesConfigFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeBytesConfigFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeBytesConfigFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeBytesConfigFilePriority.check_attributes_conformity() == False
            assert self.failedChangeBytesConfigFilePriority.to_dict() == {}
            assert str(self.failedChangeBytesConfigFilePriority) == "class not conform"

            setattr(self.failedChangeBytesConfigFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeBytesConfigFilePriority.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedChangeBytesConfigFilePriority.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedChangeBytesConfigFilePriority.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedChangeBytesConfigFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeBytesConfigFilePriority
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedChangeBytesConfigFilePriority.to_dict()
        checksum = self.failedChangeBytesConfigFilePriority.checksum

        assert self.failedChangeBytesConfigFilePriority.update("not_a_dict") == False
        assert self.failedChangeBytesConfigFilePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeBytesConfigFilePriority.from_dict("not_a_dict") == False
        assert self.failedChangeBytesConfigFilePriority.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedChangeBytesConfigFilePriority.checksum == checksum

        with mock.patch.object(FailedChangeBytesFilePriority, "to_dict", return_value=False):
            assert self.failedChangeBytesConfigFilePriority.to_dict() == {}
        with mock.patch.object(FailedChangeBytesFilePriority, "from_dict", return_value=False):
            assert self.failedChangeBytesConfigFilePriority.from_dict(data) == False
        with mock.patch.object(FailedChangeBytesFilePriority, "check_attributes_conformity", return_value=False):
            assert self.failedChangeBytesConfigFilePriority.check_attributes_conformity() == False

        self.failedChangeBytesConfigFilePriority.lock()
        assert self.failedChangeBytesConfigFilePriority.update({"targetConfigIsValid": False}) == False
        assert self.failedChangeBytesConfigFilePriority.from_dict(data) == False