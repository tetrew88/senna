"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedRemoveBytesFileTag import *

class Test_failedRemoveBytesFileTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveBytesFileTag

            attribute:
                failedRemoveBytesFileTag: class to test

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
        self.failedRemoveBytesFileTag = FailedRemoveBytesFileTag(
            id=1,
            tagAction="remove",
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
            event="failed remove bytes file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveBytesFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveBytesFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRemoveFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRemoveBytesFileTag, FailedRemoveBytesFileTag)
        assert isinstance(self.failedRemoveBytesFileTag, FileTagsError)
        assert isinstance(self.failedRemoveBytesFileTag, ClassTagsError)
        assert isinstance(self.failedRemoveBytesFileTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveBytesFileTag, ClassError)
        assert isinstance(self.failedRemoveBytesFileTag, BytesFileError)
        assert isinstance(self.failedRemoveBytesFileTag, BytesFileEvent)
        assert isinstance(self.failedRemoveBytesFileTag, ClassEvent)
        assert isinstance(self.failedRemoveBytesFileTag, Error)
        assert isinstance(self.failedRemoveBytesFileTag, Event)
        assert isinstance(self.failedRemoveBytesFileTag, MainClass)
        assert isinstance(self.failedRemoveBytesFileTag, Exception)

        assert self.failedRemoveBytesFileTag.id == 1
        assert self.failedRemoveBytesFileTag.tagAction == "remove"
        assert self.failedRemoveBytesFileTag.targetTag == "critical"
        assert self.failedRemoveBytesFileTag.targetId == 42
        assert self.failedRemoveBytesFileTag.eventType == "bytesFileTagsError"
        assert self.failedRemoveBytesFileTag.event == "failed remove bytes file tag"
        assert self.failedRemoveBytesFileTag.eventCode == 500
        assert self.failedRemoveBytesFileTag.classType == "FailedRemoveBytesFileTag"
        assert self.failedRemoveBytesFileTag.className == "FailedRemoveBytesFileTag"
        assert self.failedRemoveBytesFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveBytesFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileTagsError"
        assert defaultErr.event == "failed remove bytes file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveBytesFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveBytesFileTag):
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
            FailedRemoveBytesFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveBytesFileTag.to_dict()
        createdError = FailedRemoveBytesFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveBytesFileTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveBytesFileTag.to_json()
        createdError = FailedRemoveBytesFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveBytesFileTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveBytesFileTag.to_bytes()
        createdError = FailedRemoveBytesFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveBytesFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveBytesFileTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRemoveBytesFileTag.set_target_from_file, self.failedRemoveBytesFileTag.set_target_from_instance):
            self.failedRemoveBytesFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveBytesFileTag.targetId == 55
            assert self.failedRemoveBytesFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveBytesFileTag.targetClassName == "CustomFile"
            assert self.failedRemoveBytesFileTag.targetClassId == 12
            assert self.failedRemoveBytesFileTag.targetClassCode == 0x120
            assert self.failedRemoveBytesFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveBytesFileTag.targetFileName == sourceFile.fileName
            assert self.failedRemoveBytesFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedRemoveBytesFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRemoveBytesFileTag.targetId == 55
            assert self.failedRemoveBytesFileTag.targetFileSize == sourceFile.fileSize

        self.failedRemoveBytesFileTag.lock()
        assert self.failedRemoveBytesFileTag.set_target_from_file(sourceFile) == False
        assert self.failedRemoveBytesFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRemoveBytesFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRemoveBytesFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRemoveBytesFileTag.update({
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
        assert self.failedRemoveBytesFileTag.targetFilePath == "data/updated.bin"
        assert self.failedRemoveBytesFileTag.targetFileName == "updated.bin"
        assert self.failedRemoveBytesFileTag.targetFileSize == 88
        assert self.failedRemoveBytesFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRemoveBytesFileTag.targetId == 43
        assert self.failedRemoveBytesFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRemoveBytesFileTag(
            targetTag="_identity",
            tagAction="remove_identity",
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
            event="failed remove bytes file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRemoveFileTag_identity",
            description="instance of failed remove bytes file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRemoveFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed remove bytes file tag error_identity",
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
                FailedRemoveBytesFileTag.__init_from_dict__(instance.to_dict()),
                FailedRemoveBytesFileTag.__init_from_json__(instance.to_json()),
                FailedRemoveBytesFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRemoveBytesFileTag, FileEvent)
        assert isinstance(self.failedRemoveBytesFileTag, FileError)
        assert isinstance(self.failedRemoveBytesFileTag, FileTagsError)
        assert isinstance(self.failedRemoveBytesFileTag, FailedRemoveFileTag)
        assert isinstance(self.failedRemoveBytesFileTag, BytesFileEvent)
        assert isinstance(self.failedRemoveBytesFileTag, BytesFileError)
        assert isinstance(self.failedRemoveBytesFileTag, BytesFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRemoveBytesFileTag.set_target_from_file, self.failedRemoveBytesFileTag.set_target_from_instance):
            self.failedRemoveBytesFileTag.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveBytesFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveBytesFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveBytesFileTag.targetBytesIsAnalyzed == True
            assert self.failedRemoveBytesFileTag.targetBytesFormat == "png"
            assert self.failedRemoveBytesFileTag.targetBytesIsBinary == True

            checksum = self.failedRemoveBytesFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedRemoveBytesFileTag.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedRemoveBytesFileTag()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedRemoveBytesFileTag(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedRemoveBytesFileTag, attrName, newValue)
            assert getattr(self.failedRemoveBytesFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveBytesFileTag, attrName, badValue)

            assert getattr(self.failedRemoveBytesFileTag, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRemoveBytesFileTag, attrName)
            assert getattr(self.failedRemoveBytesFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedRemoveBytesFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedRemoveBytesFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedRemoveBytesFileTag.check_attributes_conformity() == False
            assert self.failedRemoveBytesFileTag.to_dict() == {}
            assert str(self.failedRemoveBytesFileTag) == "class not conform"

            setattr(self.failedRemoveBytesFileTag, f"_{attrName}", goodValue)
            assert self.failedRemoveBytesFileTag.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedRemoveBytesFileTag.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedRemoveBytesFileTag.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedRemoveBytesFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRemoveBytesFileTag
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedRemoveBytesFileTag.to_dict()
        checksum = self.failedRemoveBytesFileTag.checksum

        assert self.failedRemoveBytesFileTag.update("not_a_dict") == False
        assert self.failedRemoveBytesFileTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveBytesFileTag.from_dict("not_a_dict") == False
        assert self.failedRemoveBytesFileTag.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedRemoveBytesFileTag.checksum == checksum

        with mock.patch.object(FailedRemoveFileTag, "to_dict", return_value=False):
            assert self.failedRemoveBytesFileTag.to_dict() == {}
        with mock.patch.object(FailedRemoveFileTag, "from_dict", return_value=False):
            assert self.failedRemoveBytesFileTag.from_dict(data) == False
        with mock.patch.object(FailedRemoveFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedRemoveBytesFileTag.check_attributes_conformity() == False

        self.failedRemoveBytesFileTag.lock()
        assert self.failedRemoveBytesFileTag.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedRemoveBytesFileTag.from_dict(data) == False
