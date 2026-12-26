"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedAddBytesFileTag import *

class Test_failedAddBytesFileTag_u(unittest.TestCase):
    """
        testing class of the FailedAddBytesFileTag

            attribute:
                failedAddBytesFileTag: class to test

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
        self.failedAddBytesFileTag = FailedAddBytesFileTag(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="bytesFileTagsError",
            event="failed add bytes file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddBytesFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddBytesFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddBytesFileTag, FailedAddBytesFileTag)
        assert isinstance(self.failedAddBytesFileTag, FileTagsError)
        assert isinstance(self.failedAddBytesFileTag, ClassTagsError)
        assert isinstance(self.failedAddBytesFileTag, ClassTagsEvent)
        assert isinstance(self.failedAddBytesFileTag, ClassError)
        assert isinstance(self.failedAddBytesFileTag, BytesFileError)
        assert isinstance(self.failedAddBytesFileTag, BytesFileEvent)
        assert isinstance(self.failedAddBytesFileTag, ClassEvent)
        assert isinstance(self.failedAddBytesFileTag, Error)
        assert isinstance(self.failedAddBytesFileTag, Event)
        assert isinstance(self.failedAddBytesFileTag, MainClass)
        assert isinstance(self.failedAddBytesFileTag, Exception)

        assert self.failedAddBytesFileTag.id == 1
        assert self.failedAddBytesFileTag.tagAction == "add"
        assert self.failedAddBytesFileTag.targetTag == "critical"
        assert self.failedAddBytesFileTag.targetId == 42
        assert self.failedAddBytesFileTag.eventType == "bytesFileTagsError"
        assert self.failedAddBytesFileTag.event == "failed add bytes file tag"
        assert self.failedAddBytesFileTag.eventCode == 500
        assert self.failedAddBytesFileTag.classType == "FailedAddBytesFileTag"
        assert self.failedAddBytesFileTag.className == "FailedAddBytesFileTag"
        assert self.failedAddBytesFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddBytesFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileTagsError"
        assert defaultErr.event == "failed add bytes file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddBytesFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddBytesFileTag):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            FailedAddBytesFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddBytesFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddBytesFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddBytesFileTag.to_dict()
        createdError = FailedAddBytesFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesFileTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddBytesFileTag.to_json()
        createdError = FailedAddBytesFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesFileTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddBytesFileTag.to_bytes()
        createdError = FailedAddBytesFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesFileTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddBytesFileTag.set_target_from_file, self.failedAddBytesFileTag.set_target_from_instance):
            self.failedAddBytesFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAddBytesFileTag.targetId == 55
            assert self.failedAddBytesFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddBytesFileTag.targetClassName == "CustomFile"
            assert self.failedAddBytesFileTag.targetClassId == 12
            assert self.failedAddBytesFileTag.targetClassCode == 0x120
            assert self.failedAddBytesFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddBytesFileTag.targetFileName == sourceFile.fileName
            assert self.failedAddBytesFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedAddBytesFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAddBytesFileTag.targetId == 55
            assert self.failedAddBytesFileTag.targetFileSize == sourceFile.fileSize

        self.failedAddBytesFileTag.lock()
        assert self.failedAddBytesFileTag.set_target_from_file(sourceFile) == False
        assert self.failedAddBytesFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAddBytesFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAddBytesFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAddBytesFileTag.update({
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
        assert self.failedAddBytesFileTag.targetFilePath == "data/updated.bin"
        assert self.failedAddBytesFileTag.targetFileName == "updated.bin"
        assert self.failedAddBytesFileTag.targetFileSize == 88
        assert self.failedAddBytesFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAddBytesFileTag.targetId == 43
        assert self.failedAddBytesFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddBytesFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            eventType="fileTagsError_identity",
            event="failed add bytes file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add bytes file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add bytes file tag error_identity",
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
                FailedAddBytesFileTag.__init_from_dict__(instance.to_dict()),
                FailedAddBytesFileTag.__init_from_json__(instance.to_json()),
                FailedAddBytesFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAddBytesFileTag, FileEvent)
        assert isinstance(self.failedAddBytesFileTag, FileError)
        assert isinstance(self.failedAddBytesFileTag, FileTagsError)
        assert isinstance(self.failedAddBytesFileTag, FailedAddFileTag)
        assert isinstance(self.failedAddBytesFileTag, BytesFileEvent)
        assert isinstance(self.failedAddBytesFileTag, BytesFileError)
        assert isinstance(self.failedAddBytesFileTag, BytesFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedAddBytesFileTag.set_target_from_file, self.failedAddBytesFileTag.set_target_from_instance):
            self.failedAddBytesFileTag.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedAddBytesFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddBytesFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddBytesFileTag.targetBytesIsAnalyzed == True
            assert self.failedAddBytesFileTag.targetBytesFormat == "png"
            assert self.failedAddBytesFileTag.targetBytesIsBinary == True

            checksum = self.failedAddBytesFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddBytesFileTag.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedAddBytesFileTag()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedAddBytesFileTag(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddBytesFileTag(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedAddBytesFileTag(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedAddBytesFileTag, attrName, newValue)
            assert getattr(self.failedAddBytesFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddBytesFileTag, attrName, badValue)

            assert getattr(self.failedAddBytesFileTag, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAddBytesFileTag, attrName)
            assert getattr(self.failedAddBytesFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddBytesFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddBytesFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddBytesFileTag.check_attributes_conformity() == False
            assert self.failedAddBytesFileTag.to_dict() == {}
            assert str(self.failedAddBytesFileTag) == "class not conform"

            setattr(self.failedAddBytesFileTag, f"_{attrName}", goodValue)
            assert self.failedAddBytesFileTag.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedAddBytesFileTag.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedAddBytesFileTag.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedAddBytesFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddBytesFileTag
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedAddBytesFileTag.to_dict()
        checksum = self.failedAddBytesFileTag.checksum

        assert self.failedAddBytesFileTag.update("not_a_dict") == False
        assert self.failedAddBytesFileTag.update({"unknownKey": 1}) == False
        assert self.failedAddBytesFileTag.from_dict("not_a_dict") == False
        assert self.failedAddBytesFileTag.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedAddBytesFileTag.checksum == checksum

        with mock.patch.object(FailedAddFileTag, "to_dict", return_value=False):
            assert self.failedAddBytesFileTag.to_dict() == {}
        with mock.patch.object(FailedAddFileTag, "from_dict", return_value=False):
            assert self.failedAddBytesFileTag.from_dict(data) == False
        with mock.patch.object(FailedAddFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedAddBytesFileTag.check_attributes_conformity() == False

        self.failedAddBytesFileTag.lock()
        assert self.failedAddBytesFileTag.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedAddBytesFileTag.from_dict(data) == False
