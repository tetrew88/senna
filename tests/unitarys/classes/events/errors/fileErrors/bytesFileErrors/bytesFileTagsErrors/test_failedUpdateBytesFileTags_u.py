"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedUpdateBytesFileTags import *

class Test_failedUpdateBytesFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileTags

            attribute:
                failedUpdateBytesFileTags: class to test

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
        self.failedUpdateBytesFileTags = FailedUpdateBytesFileTags(
            id=1,
            tagAction="update",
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
            event="failed update bytes file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesFileTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesFileTags, FailedUpdateBytesFileTags)
        assert isinstance(self.failedUpdateBytesFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateBytesFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateBytesFileTags, ClassError)
        assert isinstance(self.failedUpdateBytesFileTags, BytesFileError)
        assert isinstance(self.failedUpdateBytesFileTags, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesFileTags, ClassEvent)
        assert isinstance(self.failedUpdateBytesFileTags, Error)
        assert isinstance(self.failedUpdateBytesFileTags, Event)
        assert isinstance(self.failedUpdateBytesFileTags, MainClass)
        assert isinstance(self.failedUpdateBytesFileTags, Exception)

        assert self.failedUpdateBytesFileTags.id == 1
        assert self.failedUpdateBytesFileTags.tagAction == "update"
        assert self.failedUpdateBytesFileTags.targetTag == "critical"
        assert self.failedUpdateBytesFileTags.targetId == 42
        assert self.failedUpdateBytesFileTags.eventType == "bytesFileTagsError"
        assert self.failedUpdateBytesFileTags.event == "failed update bytes file tags"
        assert self.failedUpdateBytesFileTags.eventCode == 500
        assert self.failedUpdateBytesFileTags.classType == "FailedUpdateBytesFileTags"
        assert self.failedUpdateBytesFileTags.className == "FailedUpdateBytesFileTags"
        assert self.failedUpdateBytesFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileTagsError"
        assert defaultErr.event == "failed update bytes file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesFileTags):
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
            FailedUpdateBytesFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesFileTags.to_dict()
        createdError = FailedUpdateBytesFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesFileTags.to_json()
        createdError = FailedUpdateBytesFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesFileTags.to_bytes()
        createdError = FailedUpdateBytesFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesFileTags.set_target_from_file, self.failedUpdateBytesFileTags.set_target_from_instance):
            self.failedUpdateBytesFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesFileTags.targetId == 55
            assert self.failedUpdateBytesFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateBytesFileTags.targetClassId == 12
            assert self.failedUpdateBytesFileTags.targetClassCode == 0x120
            assert self.failedUpdateBytesFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesFileTags.targetId == 55
            assert self.failedUpdateBytesFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesFileTags.lock()
        assert self.failedUpdateBytesFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesFileTags.update({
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
        assert self.failedUpdateBytesFileTags.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesFileTags.targetFileName == "updated.bin"
        assert self.failedUpdateBytesFileTags.targetFileSize == 88
        assert self.failedUpdateBytesFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesFileTags.targetId == 43
        assert self.failedUpdateBytesFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesFileTags(
            targetTag="_identity",
            tagAction="update_identity",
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
            event="failed update bytes file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update bytes file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes file tags error_identity",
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
                FailedUpdateBytesFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateBytesFileTags.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesFileTags, FileEvent)
        assert isinstance(self.failedUpdateBytesFileTags, FileError)
        assert isinstance(self.failedUpdateBytesFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateBytesFileTags, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesFileTags, BytesFileError)
        assert isinstance(self.failedUpdateBytesFileTags, BytesFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateBytesFileTags.set_target_from_file, self.failedUpdateBytesFileTags.set_target_from_instance):
            self.failedUpdateBytesFileTags.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesFileTags.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesFileTags.targetBytesFormat == "png"
            assert self.failedUpdateBytesFileTags.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesFileTags.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesFileTags()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesFileTags(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesFileTags, attrName, newValue)
            assert getattr(self.failedUpdateBytesFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesFileTags, attrName, badValue)

            assert getattr(self.failedUpdateBytesFileTags, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesFileTags, attrName)
            assert getattr(self.failedUpdateBytesFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesFileTags.check_attributes_conformity() == False
            assert self.failedUpdateBytesFileTags.to_dict() == {}
            assert str(self.failedUpdateBytesFileTags) == "class not conform"

            setattr(self.failedUpdateBytesFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesFileTags.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesFileTags.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesFileTags.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesFileTags
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedUpdateBytesFileTags.to_dict()
        checksum = self.failedUpdateBytesFileTags.checksum

        assert self.failedUpdateBytesFileTags.update("not_a_dict") == False
        assert self.failedUpdateBytesFileTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesFileTags.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesFileTags.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesFileTags.checksum == checksum

        with mock.patch.object(FailedUpdateFileTags, "to_dict", return_value=False):
            assert self.failedUpdateBytesFileTags.to_dict() == {}
        with mock.patch.object(FailedUpdateFileTags, "from_dict", return_value=False):
            assert self.failedUpdateBytesFileTags.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileTags, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesFileTags.check_attributes_conformity() == False

        self.failedUpdateBytesFileTags.lock()
        assert self.failedUpdateBytesFileTags.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesFileTags.from_dict(data) == False
