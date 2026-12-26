"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedDeserializeBytesFile import *

class Test_failedDeserializeBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeBytesFile

            attribute:
                failedDeserializeBytesFile: class to test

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
        self.failedDeserializeBytesFile = FailedDeserializeBytesFile(
            id=1,
            serializationFormat="json",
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
            eventType="bytesFileSerializationError",
            event="failed deserialize bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeBytesFile, FailedDeserializeBytesFile)
        assert isinstance(self.failedDeserializeBytesFile, FileSerializationError)
        assert isinstance(self.failedDeserializeBytesFile, ClassSerializationError)
        assert isinstance(self.failedDeserializeBytesFile, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeBytesFile, ClassError)
        assert isinstance(self.failedDeserializeBytesFile, BytesFileError)
        assert isinstance(self.failedDeserializeBytesFile, BytesFileEvent)
        assert isinstance(self.failedDeserializeBytesFile, ClassEvent)
        assert isinstance(self.failedDeserializeBytesFile, Error)
        assert isinstance(self.failedDeserializeBytesFile, Event)
        assert isinstance(self.failedDeserializeBytesFile, MainClass)
        assert isinstance(self.failedDeserializeBytesFile, Exception)

        assert self.failedDeserializeBytesFile.id == 1
        assert self.failedDeserializeBytesFile.serializationFormat == "json"
        assert self.failedDeserializeBytesFile.targetId == 42
        assert self.failedDeserializeBytesFile.eventType == "bytesFileSerializationError"
        assert self.failedDeserializeBytesFile.event == "failed deserialize bytes file"
        assert self.failedDeserializeBytesFile.eventCode == 422
        assert self.failedDeserializeBytesFile.classType == "FailedDeserializeBytesFile"
        assert self.failedDeserializeBytesFile.className == "FailedDeserializeBytesFile"
        assert self.failedDeserializeBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileSerializationError"
        assert defaultErr.event == "failed deserialize bytes file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeBytesFile):
            raise defaultErr
        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            FailedDeserializeBytesFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeBytesFile.to_dict()
        createdError = FailedDeserializeBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeBytesFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeBytesFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeBytesFile.to_json()
        createdError = FailedDeserializeBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeBytesFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeBytesFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeBytesFile.to_bytes()
        createdError = FailedDeserializeBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeBytesFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeBytesFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeserializeBytesFile.set_target_from_file, self.failedDeserializeBytesFile.set_target_from_instance):
            self.failedDeserializeBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeBytesFile.targetId == 55
            assert self.failedDeserializeBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeBytesFile.targetClassName == "CustomFile"
            assert self.failedDeserializeBytesFile.targetClassId == 12
            assert self.failedDeserializeBytesFile.targetClassCode == 0x120
            assert self.failedDeserializeBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeBytesFile.targetFileName == sourceFile.fileName
            assert self.failedDeserializeBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeserializeBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDeserializeBytesFile.targetId == 55
            assert self.failedDeserializeBytesFile.targetFileSize == sourceFile.fileSize

        self.failedDeserializeBytesFile.lock()
        assert self.failedDeserializeBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedDeserializeBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeserializeBytesFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeserializeBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeserializeBytesFile.update({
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
        assert self.failedDeserializeBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedDeserializeBytesFile.targetFileName == "updated.bin"
        assert self.failedDeserializeBytesFile.targetFileSize == 88
        assert self.failedDeserializeBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeserializeBytesFile.targetId == 43
        assert self.failedDeserializeBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeBytesFile(
            serializationFormat="json_identity",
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
            eventType="fileSerializationError_identity",
            event="failed deserialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeFile_identity",
            description="instance of failed deserialize bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize bytes file error_identity",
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
                FailedDeserializeBytesFile.__init_from_dict__(instance.to_dict()),
                FailedDeserializeBytesFile.__init_from_json__(instance.to_json()),
                FailedDeserializeBytesFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedDeserializeBytesFile, FileEvent)
        assert isinstance(self.failedDeserializeBytesFile, FileError)
        assert isinstance(self.failedDeserializeBytesFile, FileSerializationError)
        assert isinstance(self.failedDeserializeBytesFile, FailedDeserializeFile)
        assert isinstance(self.failedDeserializeBytesFile, BytesFileEvent)
        assert isinstance(self.failedDeserializeBytesFile, BytesFileError)
        assert isinstance(self.failedDeserializeBytesFile, BytesFileSerializationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeserializeBytesFile.set_target_from_file, self.failedDeserializeBytesFile.set_target_from_instance):
            self.failedDeserializeBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeBytesFile.targetBytesIsAnalyzed == True
            assert self.failedDeserializeBytesFile.targetBytesFormat == "png"
            assert self.failedDeserializeBytesFile.targetBytesIsBinary == True

            checksum = self.failedDeserializeBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedDeserializeBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedDeserializeBytesFile, attrName, newValue)
            assert getattr(self.failedDeserializeBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeBytesFile, attrName, badValue)

            assert getattr(self.failedDeserializeBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDeserializeBytesFile, attrName)
            assert getattr(self.failedDeserializeBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeBytesFile.check_attributes_conformity() == False
            assert self.failedDeserializeBytesFile.to_dict() == {}
            assert str(self.failedDeserializeBytesFile) == "class not conform"

            setattr(self.failedDeserializeBytesFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedDeserializeBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedDeserializeBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedDeserializeBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedDeserializeBytesFile.to_dict()
        checksum = self.failedDeserializeBytesFile.checksum

        assert self.failedDeserializeBytesFile.update("not_a_dict") == False
        assert self.failedDeserializeBytesFile.update({"unknownKey": 1}) == False
        assert self.failedDeserializeBytesFile.from_dict("not_a_dict") == False
        assert self.failedDeserializeBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedDeserializeBytesFile.checksum == checksum

        with mock.patch.object(FailedDeserializeFile, "to_dict", return_value=False):
            assert self.failedDeserializeBytesFile.to_dict() == {}
        with mock.patch.object(FailedDeserializeFile, "from_dict", return_value=False):
            assert self.failedDeserializeBytesFile.from_dict(data) == False
        with mock.patch.object(FailedDeserializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeserializeBytesFile.check_attributes_conformity() == False

        self.failedDeserializeBytesFile.lock()
        assert self.failedDeserializeBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedDeserializeBytesFile.from_dict(data) == False
