"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.bytesFileMetadataError import *

class Test_bytesFileMetadataError_u(unittest.TestCase):
    """
        testing class of the BytesFileMetadataError

            attribute:
                bytesFileMetadataError: class to test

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
        self.bytesFileMetadataError = BytesFileMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="bytesFileMetadataError",
            event="bytes file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileMetadataError, BytesFileMetadataError)
        assert isinstance(self.bytesFileMetadataError, ClassMetadataError)
        assert isinstance(self.bytesFileMetadataError, ClassMetadataEvent)
        assert isinstance(self.bytesFileMetadataError, ClassError)
        assert isinstance(self.bytesFileMetadataError, BytesFileError)
        assert isinstance(self.bytesFileMetadataError, BytesFileEvent)
        assert isinstance(self.bytesFileMetadataError, ClassEvent)
        assert isinstance(self.bytesFileMetadataError, Error)
        assert isinstance(self.bytesFileMetadataError, Event)
        assert isinstance(self.bytesFileMetadataError, MainClass)
        assert isinstance(self.bytesFileMetadataError, Exception)

        assert self.bytesFileMetadataError.id == 1
        assert self.bytesFileMetadataError.metadataField == "description"
        assert self.bytesFileMetadataError.modifiedKeys == ["description"]
        assert self.bytesFileMetadataError.targetId == 42
        assert self.bytesFileMetadataError.eventType == "bytesFileMetadataError"
        assert self.bytesFileMetadataError.event == "bytes file metadata error"
        assert self.bytesFileMetadataError.eventCode == 500
        assert self.bytesFileMetadataError.classType == "BytesFileMetadataError"
        assert self.bytesFileMetadataError.className == "BytesFileMetadataError"
        assert self.bytesFileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileMetadataError"
        assert defaultErr.event == "bytes file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            BytesFileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileMetadataError.to_dict()
        createdError = BytesFileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileMetadataError.to_json()
        createdError = BytesFileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileMetadataError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileMetadataError.to_bytes()
        createdError = BytesFileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileMetadataError)
        assert isinstance(createdError, BytesFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileMetadataError.set_target_from_file, self.bytesFileMetadataError.set_target_from_instance):
            self.bytesFileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMetadataError.targetId == 55
            assert self.bytesFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMetadataError.targetClassName == "CustomFile"
            assert self.bytesFileMetadataError.targetClassId == 12
            assert self.bytesFileMetadataError.targetClassCode == 0x120
            assert self.bytesFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.bytesFileMetadataError.targetFileName == sourceFile.fileName
            assert self.bytesFileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileMetadataError.targetId == 55
            assert self.bytesFileMetadataError.targetFileSize == sourceFile.fileSize

        self.bytesFileMetadataError.lock()
        assert self.bytesFileMetadataError.set_target_from_file(sourceFile) == False
        assert self.bytesFileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileMetadataError.update({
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
        assert self.bytesFileMetadataError.targetFilePath == "data/updated.bin"
        assert self.bytesFileMetadataError.targetFileName == "updated.bin"
        assert self.bytesFileMetadataError.targetFileSize == 88
        assert self.bytesFileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileMetadataError.targetId == 43
        assert self.bytesFileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileMetadataError, attrName, new=badValue):
                assert self.bytesFileMetadataError.check_attributes_conformity() == False
                assert self.bytesFileMetadataError.to_dict() == {}
                assert str(self.bytesFileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileMetadataError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesFileMetadataError.to_dict()
        checksum = self.bytesFileMetadataError.checksum

        assert self.bytesFileMetadataError.update(False) == False
        assert self.bytesFileMetadataError.update({"unknownOnly": 123}) == False
        assert self.bytesFileMetadataError.from_dict(False) == False
        assert self.bytesFileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(FileMetadataError, 'from_dict', return_value=False):
            assert self.bytesFileMetadataError.from_dict(data) == False

        with patch.object(FileMetadataError, 'to_dict', return_value=False):
            assert self.bytesFileMetadataError.to_dict() == {}

        assert self.bytesFileMetadataError.checksum == checksum

        self.bytesFileMetadataError.lock()
        checksum = self.bytesFileMetadataError.checksum
        assert self.bytesFileMetadataError.update({"targetFileSize": 999}) == False
        assert self.bytesFileMetadataError.from_dict(data) == False
        assert self.bytesFileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="bytes file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of bytes file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes file metadata error of the core_identity",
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
                BytesFileMetadataError.__init_from_dict__(instance.to_dict()),
                BytesFileMetadataError.__init_from_json__(instance.to_json()),
                BytesFileMetadataError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileMetadataError, FileEvent)
        assert isinstance(self.bytesFileMetadataError, FileError)
        assert isinstance(self.bytesFileMetadataError, FileMetadataError)
        assert isinstance(self.bytesFileMetadataError, BytesFileEvent)
        assert isinstance(self.bytesFileMetadataError, BytesFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileMetadataError.set_target_from_file, self.bytesFileMetadataError.set_target_from_instance):
            self.bytesFileMetadataError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.bytesFileMetadataError.targetBytesIsAnalyzed == True
            assert self.bytesFileMetadataError.targetBytesFormat == "png"
            assert self.bytesFileMetadataError.targetBytesIsBinary == True

            checksum = self.bytesFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileMetadataError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileMetadataError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileMetadataError, attrName, newValue)
            assert getattr(self.bytesFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileMetadataError, attrName, badValue)

            assert getattr(self.bytesFileMetadataError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileMetadataError, attrName)
            assert getattr(self.bytesFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileMetadataError.check_attributes_conformity() == False
            assert self.bytesFileMetadataError.to_dict() == {}
            assert str(self.bytesFileMetadataError) == "class not conform"

            setattr(self.bytesFileMetadataError, f"_{attrName}", goodValue)
            assert self.bytesFileMetadataError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileMetadataError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileMetadataError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileMetadataError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileMetadataError.to_dict()
        checksum = self.bytesFileMetadataError.checksum

        assert self.bytesFileMetadataError.update("not_a_dict") == False
        assert self.bytesFileMetadataError.update({"unknownKey": 1}) == False
        assert self.bytesFileMetadataError.from_dict("not_a_dict") == False
        assert self.bytesFileMetadataError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMetadataError.checksum == checksum

        with mock.patch.object(FileMetadataError, "to_dict", return_value=False):
            assert self.bytesFileMetadataError.to_dict() == {}
        with mock.patch.object(FileMetadataError, "from_dict", return_value=False):
            assert self.bytesFileMetadataError.from_dict(data) == False
        with mock.patch.object(FileMetadataError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileMetadataError.check_attributes_conformity() == False

        self.bytesFileMetadataError.lock()
        assert self.bytesFileMetadataError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMetadataError.from_dict(data) == False
