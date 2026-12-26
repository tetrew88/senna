"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.bytesFileSerializationError import *

class Test_bytesFileSerializationError_u(unittest.TestCase):
    """
        testing class of the BytesFileSerializationError

            attribute:
                bytesFileSerializationError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileSerializationError = BytesFileSerializationError(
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
            event="bytes file serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileSerializationError, BytesFileSerializationError)
        assert isinstance(self.bytesFileSerializationError, ClassSerializationError)
        assert isinstance(self.bytesFileSerializationError, ClassSerializationEvent)
        assert isinstance(self.bytesFileSerializationError, ClassError)
        assert isinstance(self.bytesFileSerializationError, BytesFileError)
        assert isinstance(self.bytesFileSerializationError, BytesFileEvent)
        assert isinstance(self.bytesFileSerializationError, ClassEvent)
        assert isinstance(self.bytesFileSerializationError, Error)
        assert isinstance(self.bytesFileSerializationError, Event)
        assert isinstance(self.bytesFileSerializationError, MainClass)
        assert isinstance(self.bytesFileSerializationError, Exception)

        assert self.bytesFileSerializationError.id == 1
        assert self.bytesFileSerializationError.serializationFormat == "json"
        assert self.bytesFileSerializationError.targetId == 42
        assert self.bytesFileSerializationError.eventType == "bytesFileSerializationError"
        assert self.bytesFileSerializationError.event == "bytes file serialization error"
        assert self.bytesFileSerializationError.eventCode == 500
        assert self.bytesFileSerializationError.classType == "BytesFileSerializationError"
        assert self.bytesFileSerializationError.className == "BytesFileSerializationError"
        assert self.bytesFileSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileSerializationError"
        assert defaultErr.event == "bytes file serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileSerializationError):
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
            BytesFileSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileSerializationError.to_dict()
        createdError = BytesFileSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileSerializationError.to_json()
        createdError = BytesFileSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileSerializationError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileSerializationError.to_bytes()
        createdError = BytesFileSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileSerializationError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "bytesFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileSerializationError.set_target_from_file, self.bytesFileSerializationError.set_target_from_instance):
            self.bytesFileSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSerializationError.targetId == 55
            assert self.bytesFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSerializationError.targetClassName == "CustomFile"
            assert self.bytesFileSerializationError.targetClassId == 12
            assert self.bytesFileSerializationError.targetClassCode == 0x120
            assert self.bytesFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileSerializationError.targetFileName == sourceFile.fileName
            assert self.bytesFileSerializationError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileSerializationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileSerializationError.targetId == 55
            assert self.bytesFileSerializationError.targetFileSize == sourceFile.fileSize

        self.bytesFileSerializationError.lock()
        assert self.bytesFileSerializationError.set_target_from_file(sourceFile) == False
        assert self.bytesFileSerializationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileSerializationError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileSerializationError.update({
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
        assert self.bytesFileSerializationError.targetFilePath == "data/updated.bin"
        assert self.bytesFileSerializationError.targetFileName == "updated.bin"
        assert self.bytesFileSerializationError.targetFileSize == 88
        assert self.bytesFileSerializationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileSerializationError.targetId == 43
        assert self.bytesFileSerializationError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileSerializationError, attrName, new=badValue):
                assert self.bytesFileSerializationError.check_attributes_conformity() == False
                assert self.bytesFileSerializationError.to_dict() == {}
                assert str(self.bytesFileSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileSerializationError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileSerializationError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesFileSerializationError.to_dict()
        checksum = self.bytesFileSerializationError.checksum

        assert self.bytesFileSerializationError.update(False) == False
        assert self.bytesFileSerializationError.update({"unknownOnly": 123}) == False
        assert self.bytesFileSerializationError.from_dict(False) == False
        assert self.bytesFileSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(FileSerializationError, 'from_dict', return_value=False):
            assert self.bytesFileSerializationError.from_dict(data) == False

        with patch.object(FileSerializationError, 'to_dict', return_value=False):
            assert self.bytesFileSerializationError.to_dict() == {}

        assert self.bytesFileSerializationError.checksum == checksum

        self.bytesFileSerializationError.lock()
        checksum = self.bytesFileSerializationError.checksum
        assert self.bytesFileSerializationError.update({"targetFileSize": 999}) == False
        assert self.bytesFileSerializationError.from_dict(data) == False
        assert self.bytesFileSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileSerializationError(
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
            event="bytes file serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileSerializationError_identity",
            description="instance of bytes file serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes file serialization error of the core_identity",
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
                BytesFileSerializationError.__init_from_dict__(instance.to_dict()),
                BytesFileSerializationError.__init_from_json__(instance.to_json()),
                BytesFileSerializationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileSerializationError, FileEvent)
        assert isinstance(self.bytesFileSerializationError, FileError)
        assert isinstance(self.bytesFileSerializationError, FileSerializationError)
        assert isinstance(self.bytesFileSerializationError, BytesFileEvent)
        assert isinstance(self.bytesFileSerializationError, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileSerializationError.set_target_from_file, self.bytesFileSerializationError.set_target_from_instance):
            self.bytesFileSerializationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSerializationError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSerializationError.targetFilePath == sourceFile.filePath
            assert self.bytesFileSerializationError.targetBytesIsAnalyzed == True
            assert self.bytesFileSerializationError.targetBytesFormat == "png"
            assert self.bytesFileSerializationError.targetBytesIsBinary == True

            checksum = self.bytesFileSerializationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileSerializationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileSerializationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileSerializationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileSerializationError, attrName, newValue)
            assert getattr(self.bytesFileSerializationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileSerializationError, attrName, badValue)

            assert getattr(self.bytesFileSerializationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileSerializationError, attrName)
            assert getattr(self.bytesFileSerializationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileSerializationError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileSerializationError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileSerializationError.check_attributes_conformity() == False
            assert self.bytesFileSerializationError.to_dict() == {}
            assert str(self.bytesFileSerializationError) == "class not conform"

            setattr(self.bytesFileSerializationError, f"_{attrName}", goodValue)
            assert self.bytesFileSerializationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileSerializationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileSerializationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileSerializationError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileSerializationError.to_dict()
        checksum = self.bytesFileSerializationError.checksum

        assert self.bytesFileSerializationError.update("not_a_dict") == False
        assert self.bytesFileSerializationError.update({"unknownKey": 1}) == False
        assert self.bytesFileSerializationError.from_dict("not_a_dict") == False
        assert self.bytesFileSerializationError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSerializationError.checksum == checksum

        with mock.patch.object(FileSerializationError, "to_dict", return_value=False):
            assert self.bytesFileSerializationError.to_dict() == {}
        with mock.patch.object(FileSerializationError, "from_dict", return_value=False):
            assert self.bytesFileSerializationError.from_dict(data) == False
        with mock.patch.object(FileSerializationError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileSerializationError.check_attributes_conformity() == False

        self.bytesFileSerializationError.lock()
        assert self.bytesFileSerializationError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSerializationError.from_dict(data) == False
