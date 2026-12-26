"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedUpdateFileTags import *

class Test_failedUpdateFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateFileTags

            attribute:
                failedUpdateFileTags: class to test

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
        self.failedUpdateFileTags = FailedUpdateFileTags(
            id=1,
            tagAction="update",
            targetTag="critical",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileTagsError",
            event="failed update file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateFileTags",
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
        assert isinstance(self.failedUpdateFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateFileTags, FileTagsError)
        assert isinstance(self.failedUpdateFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateFileTags, ClassError)
        assert isinstance(self.failedUpdateFileTags, FileError)
        assert isinstance(self.failedUpdateFileTags, FileEvent)
        assert isinstance(self.failedUpdateFileTags, ClassEvent)
        assert isinstance(self.failedUpdateFileTags, Error)
        assert isinstance(self.failedUpdateFileTags, Event)
        assert isinstance(self.failedUpdateFileTags, MainClass)
        assert isinstance(self.failedUpdateFileTags, Exception)

        assert self.failedUpdateFileTags.id == 1
        assert self.failedUpdateFileTags.tagAction == "update"
        assert self.failedUpdateFileTags.targetTag == "critical"
        assert self.failedUpdateFileTags.targetId == 42
        assert self.failedUpdateFileTags.eventType == "fileTagsError"
        assert self.failedUpdateFileTags.event == "failed update file tags"
        assert self.failedUpdateFileTags.eventCode == 500
        assert self.failedUpdateFileTags.classType == "FailedUpdateFileTags"
        assert self.failedUpdateFileTags.className == "FailedUpdateFileTags"
        assert self.failedUpdateFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileTagsError"
        assert defaultErr.event == "failed update file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateFileTags):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateFileTags.to_dict()
        createdError = FailedUpdateFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateFileTags.to_json()
        createdError = FailedUpdateFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateFileTags.to_bytes()
        createdError = FailedUpdateFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateFileTags.set_target_from_file, self.failedUpdateFileTags.set_target_from_instance):
            self.failedUpdateFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateFileTags.targetId == 55
            assert self.failedUpdateFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateFileTags.targetClassId == 12
            assert self.failedUpdateFileTags.targetClassCode == 0x120
            assert self.failedUpdateFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateFileTags.targetId == 55
            assert self.failedUpdateFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateFileTags.lock()
        assert self.failedUpdateFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateFileTags.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateFileTags.targetFilePath == "data/updated.txt"
        assert self.failedUpdateFileTags.targetFileName == "updated.txt"
        assert self.failedUpdateFileTags.targetFileSize == 88
        assert self.failedUpdateFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateFileTags.targetId == 43
        assert self.failedUpdateFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFileTags(
            targetTag="_identity",
            tagAction="update_identity",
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
            event="failed update file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update file tags error_identity",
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
                FailedUpdateFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateFileTags.__init_from_bytes__(instance.to_bytes())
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
