"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileDescription import *

class Test_failedUpdateBytesFileDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileDescription

            attribute:
                failedUpdateBytesFileDescription: class to test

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
        self.failedUpdateBytesFileDescription = FailedUpdateBytesFileDescription(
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
            event="failed update bytes file description",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesFileDescription",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesFileDescription",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileDescriptionTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesFileDescription, FailedUpdateBytesFileDescription)
        assert isinstance(self.failedUpdateBytesFileDescription, FileMetadataError)
        assert isinstance(self.failedUpdateBytesFileDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesFileDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesFileDescription, ClassError)
        assert isinstance(self.failedUpdateBytesFileDescription, BytesFileError)
        assert isinstance(self.failedUpdateBytesFileDescription, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesFileDescription, ClassEvent)
        assert isinstance(self.failedUpdateBytesFileDescription, Error)
        assert isinstance(self.failedUpdateBytesFileDescription, Event)
        assert isinstance(self.failedUpdateBytesFileDescription, MainClass)
        assert isinstance(self.failedUpdateBytesFileDescription, Exception)

        assert self.failedUpdateBytesFileDescription.id == 1
        assert self.failedUpdateBytesFileDescription.metadataField == "description"
        assert self.failedUpdateBytesFileDescription.modifiedKeys == ["description"]
        assert self.failedUpdateBytesFileDescription.targetId == 42
        assert self.failedUpdateBytesFileDescription.eventType == "bytesFileMetadataError"
        assert self.failedUpdateBytesFileDescription.event == "failed update bytes file description"
        assert self.failedUpdateBytesFileDescription.eventCode == 500
        assert self.failedUpdateBytesFileDescription.classType == "FailedUpdateBytesFileDescription"
        assert self.failedUpdateBytesFileDescription.className == "FailedUpdateBytesFileDescription"
        assert self.failedUpdateBytesFileDescription.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesFileDescription(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "description"
        assert defaultErr.modifiedKeys == ["description"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileMetadataError"
        assert defaultErr.event == "failed update bytes file description"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesFileDescription"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesFileDescription):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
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
            FailedUpdateBytesFileDescription(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesFileDescription.to_dict()
        createdError = FailedUpdateBytesFileDescription.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileDescription.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesFileDescription.to_json()
        createdError = FailedUpdateBytesFileDescription.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileDescription.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesFileDescription.to_bytes()
        createdError = FailedUpdateBytesFileDescription.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileDescription.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesFileDescription.set_target_from_file, self.failedUpdateBytesFileDescription.set_target_from_instance):
            self.failedUpdateBytesFileDescription.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesFileDescription.targetId == 55
            assert self.failedUpdateBytesFileDescription.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesFileDescription.targetClassName == "CustomFile"
            assert self.failedUpdateBytesFileDescription.targetClassId == 12
            assert self.failedUpdateBytesFileDescription.targetClassCode == 0x120
            assert self.failedUpdateBytesFileDescription.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesFileDescription.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesFileDescription.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesFileDescription.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesFileDescription.targetId == 55
            assert self.failedUpdateBytesFileDescription.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesFileDescription.lock()
        assert self.failedUpdateBytesFileDescription.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesFileDescription.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesFileDescription.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesFileDescription(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesFileDescription.update({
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
        assert self.failedUpdateBytesFileDescription.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesFileDescription.targetFileName == "updated.bin"
        assert self.failedUpdateBytesFileDescription.targetFileSize == 88
        assert self.failedUpdateBytesFileDescription.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesFileDescription.targetId == 43
        assert self.failedUpdateBytesFileDescription.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesFileDescription(
            metadataField="description_identity",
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
            event="failed update bytes file description_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileDescription_identity",
            description="instance of failed update bytes file description error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileDescription_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes file description error_identity",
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
                FailedUpdateBytesFileDescription.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesFileDescription.__init_from_json__(instance.to_json()),
                FailedUpdateBytesFileDescription.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesFileDescription, FileEvent)
        assert isinstance(self.failedUpdateBytesFileDescription, FileError)
        assert isinstance(self.failedUpdateBytesFileDescription, FileMetadataError)
        assert isinstance(self.failedUpdateBytesFileDescription, FailedUpdateFileDescription)
        assert isinstance(self.failedUpdateBytesFileDescription, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesFileDescription, BytesFileError)
        assert isinstance(self.failedUpdateBytesFileDescription, BytesFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateBytesFileDescription.set_target_from_file, self.failedUpdateBytesFileDescription.set_target_from_instance):
            self.failedUpdateBytesFileDescription.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesFileDescription.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesFileDescription.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesFileDescription.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesFileDescription.targetBytesFormat == "png"
            assert self.failedUpdateBytesFileDescription.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesFileDescription.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesFileDescription.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesFileDescription()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileDescription(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesFileDescription, attrName, newValue)
            assert getattr(self.failedUpdateBytesFileDescription, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesFileDescription, attrName, badValue)

            assert getattr(self.failedUpdateBytesFileDescription, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesFileDescription, attrName)
            assert getattr(self.failedUpdateBytesFileDescription, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesFileDescription, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesFileDescription, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesFileDescription.check_attributes_conformity() == False
            assert self.failedUpdateBytesFileDescription.to_dict() == {}
            assert str(self.failedUpdateBytesFileDescription) == "class not conform"

            setattr(self.failedUpdateBytesFileDescription, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesFileDescription.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesFileDescription.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesFileDescription.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesFileDescription(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesFileDescription
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedUpdateBytesFileDescription.to_dict()
        checksum = self.failedUpdateBytesFileDescription.checksum

        assert self.failedUpdateBytesFileDescription.update("not_a_dict") == False
        assert self.failedUpdateBytesFileDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesFileDescription.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesFileDescription.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesFileDescription.checksum == checksum

        with mock.patch.object(FailedUpdateFileDescription, "to_dict", return_value=False):
            assert self.failedUpdateBytesFileDescription.to_dict() == {}
        with mock.patch.object(FailedUpdateFileDescription, "from_dict", return_value=False):
            assert self.failedUpdateBytesFileDescription.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileDescription, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesFileDescription.check_attributes_conformity() == False

        self.failedUpdateBytesFileDescription.lock()
        assert self.failedUpdateBytesFileDescription.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesFileDescription.from_dict(data) == False
