"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedUnlockBytesFile import *

class Test_failedUnlockBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedUnlockBytesFile

            attribute:
                failedUnlockBytesFile: class to test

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
        self.failedUnlockBytesFile = FailedUnlockBytesFile(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileStateError",
            event="failed unlock bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnlockBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnlockBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnlockFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnlockBytesFile, FailedUnlockBytesFile)
        assert isinstance(self.failedUnlockBytesFile, FileStateError)
        assert isinstance(self.failedUnlockBytesFile, ClassStateError)
        assert isinstance(self.failedUnlockBytesFile, ClassStateEvent)
        assert isinstance(self.failedUnlockBytesFile, ClassError)
        assert isinstance(self.failedUnlockBytesFile, BytesFileError)
        assert isinstance(self.failedUnlockBytesFile, BytesFileEvent)
        assert isinstance(self.failedUnlockBytesFile, ClassEvent)
        assert isinstance(self.failedUnlockBytesFile, Error)
        assert isinstance(self.failedUnlockBytesFile, Event)
        assert isinstance(self.failedUnlockBytesFile, MainClass)
        assert isinstance(self.failedUnlockBytesFile, Exception)

        assert self.failedUnlockBytesFile.id == 1
        assert self.failedUnlockBytesFile.stateName == "readOnly"
        assert self.failedUnlockBytesFile.oldState == "True"
        assert self.failedUnlockBytesFile.newState == "False"
        assert self.failedUnlockBytesFile.targetId == 42
        assert self.failedUnlockBytesFile.eventType == "bytesFileStateError"
        assert self.failedUnlockBytesFile.event == "failed unlock bytes file"
        assert self.failedUnlockBytesFile.eventCode == 500
        assert self.failedUnlockBytesFile.classType == "FailedUnlockBytesFile"
        assert self.failedUnlockBytesFile.className == "FailedUnlockBytesFile"
        assert self.failedUnlockBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnlockBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "failed unlock bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnlockBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnlockBytesFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(newState=123)
        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnlockBytesFile.to_dict()
        createdError = FailedUnlockBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnlockBytesFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockBytesFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnlockBytesFile.to_json()
        createdError = FailedUnlockBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnlockBytesFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockBytesFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnlockBytesFile.to_bytes()
        createdError = FailedUnlockBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnlockBytesFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockBytesFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUnlockBytesFile.set_target_from_file, self.failedUnlockBytesFile.set_target_from_instance):
            self.failedUnlockBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUnlockBytesFile.targetId == 55
            assert self.failedUnlockBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnlockBytesFile.targetClassName == "CustomFile"
            assert self.failedUnlockBytesFile.targetClassId == 12
            assert self.failedUnlockBytesFile.targetClassCode == 0x120
            assert self.failedUnlockBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedUnlockBytesFile.targetFileName == sourceFile.fileName
            assert self.failedUnlockBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedUnlockBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUnlockBytesFile.targetId == 55
            assert self.failedUnlockBytesFile.targetFileSize == sourceFile.fileSize

        self.failedUnlockBytesFile.lock()
        assert self.failedUnlockBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedUnlockBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUnlockBytesFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUnlockBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUnlockBytesFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUnlockBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedUnlockBytesFile.targetFileName == "updated.bin"
        assert self.failedUnlockBytesFile.targetFileSize == 88
        assert self.failedUnlockBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUnlockBytesFile.targetId == 43
        assert self.failedUnlockBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUnlockBytesFile(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed unlock file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUnlockFile_identity",
            description="instance of failed unlock bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUnlockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed unlock bytes file error_identity",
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
                FailedUnlockBytesFile.__init_from_dict__(instance.to_dict()),
                FailedUnlockBytesFile.__init_from_json__(instance.to_json()),
                FailedUnlockBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUnlockBytesFile, FileEvent)
        assert isinstance(self.failedUnlockBytesFile, FileError)
        assert isinstance(self.failedUnlockBytesFile, FileStateError)
        assert isinstance(self.failedUnlockBytesFile, FailedUnlockFile)
        assert isinstance(self.failedUnlockBytesFile, BytesFileEvent)
        assert isinstance(self.failedUnlockBytesFile, BytesFileError)
        assert isinstance(self.failedUnlockBytesFile, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUnlockBytesFile.set_target_from_file, self.failedUnlockBytesFile.set_target_from_instance):
            self.failedUnlockBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUnlockBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnlockBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedUnlockBytesFile.targetBytesIsAnalyzed == True
            assert self.failedUnlockBytesFile.targetBytesFormat == "png"
            assert self.failedUnlockBytesFile.targetBytesIsBinary == True

            checksum = self.failedUnlockBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnlockBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUnlockBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUnlockBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUnlockBytesFile, attrName, newValue)
            assert getattr(self.failedUnlockBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockBytesFile, attrName, badValue)

            assert getattr(self.failedUnlockBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUnlockBytesFile, attrName)
            assert getattr(self.failedUnlockBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnlockBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnlockBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnlockBytesFile.check_attributes_conformity() == False
            assert self.failedUnlockBytesFile.to_dict() == {}
            assert str(self.failedUnlockBytesFile) == "class not conform"

            setattr(self.failedUnlockBytesFile, f"_{attrName}", goodValue)
            assert self.failedUnlockBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUnlockBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUnlockBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUnlockBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnlockBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedUnlockBytesFile.to_dict()
        checksum = self.failedUnlockBytesFile.checksum

        assert self.failedUnlockBytesFile.update("not_a_dict") == False
        assert self.failedUnlockBytesFile.update({"unknownKey": 1}) == False
        assert self.failedUnlockBytesFile.from_dict("not_a_dict") == False
        assert self.failedUnlockBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUnlockBytesFile.checksum == checksum

        with mock.patch.object(FailedUnlockFile, "to_dict", return_value=False):
            assert self.failedUnlockBytesFile.to_dict() == {}
        with mock.patch.object(FailedUnlockFile, "from_dict", return_value=False):
            assert self.failedUnlockBytesFile.from_dict(data) == False
        with mock.patch.object(FailedUnlockFile, "check_attributes_conformity", return_value=False):
            assert self.failedUnlockBytesFile.check_attributes_conformity() == False

        self.failedUnlockBytesFile.lock()
        assert self.failedUnlockBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUnlockBytesFile.from_dict(data) == False
