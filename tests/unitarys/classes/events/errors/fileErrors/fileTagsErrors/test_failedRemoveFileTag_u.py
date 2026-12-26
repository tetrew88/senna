"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedRemoveFileTag import *

class Test_failedRemoveFileTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveFileTag

            attribute:
                failedRemoveFileTag: class to test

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
        self.failedRemoveFileTag = FailedRemoveFileTag(
            id=1,
            tagAction="remove",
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
            event="failed remove file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveFileTag",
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
        assert isinstance(self.failedRemoveFileTag, FailedRemoveFileTag)
        assert isinstance(self.failedRemoveFileTag, FileTagsError)
        assert isinstance(self.failedRemoveFileTag, ClassTagsError)
        assert isinstance(self.failedRemoveFileTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveFileTag, ClassError)
        assert isinstance(self.failedRemoveFileTag, FileError)
        assert isinstance(self.failedRemoveFileTag, FileEvent)
        assert isinstance(self.failedRemoveFileTag, ClassEvent)
        assert isinstance(self.failedRemoveFileTag, Error)
        assert isinstance(self.failedRemoveFileTag, Event)
        assert isinstance(self.failedRemoveFileTag, MainClass)
        assert isinstance(self.failedRemoveFileTag, Exception)

        assert self.failedRemoveFileTag.id == 1
        assert self.failedRemoveFileTag.tagAction == "remove"
        assert self.failedRemoveFileTag.targetTag == "critical"
        assert self.failedRemoveFileTag.targetId == 42
        assert self.failedRemoveFileTag.eventType == "fileTagsError"
        assert self.failedRemoveFileTag.event == "failed remove file tag"
        assert self.failedRemoveFileTag.eventCode == 500
        assert self.failedRemoveFileTag.classType == "FailedRemoveFileTag"
        assert self.failedRemoveFileTag.className == "FailedRemoveFileTag"
        assert self.failedRemoveFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileTagsError"
        assert defaultErr.event == "failed remove file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveFileTag):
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
            FailedRemoveFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveFileTag.to_dict()
        createdError = FailedRemoveFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveFileTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveFileTag.to_json()
        createdError = FailedRemoveFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveFileTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveFileTag.to_bytes()
        createdError = FailedRemoveFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveFileTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRemoveFileTag.set_target_from_file, self.failedRemoveFileTag.set_target_from_instance):
            self.failedRemoveFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveFileTag.targetId == 55
            assert self.failedRemoveFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveFileTag.targetClassName == "CustomFile"
            assert self.failedRemoveFileTag.targetClassId == 12
            assert self.failedRemoveFileTag.targetClassCode == 0x120
            assert self.failedRemoveFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveFileTag.targetFileName == sourceFile.fileName
            assert self.failedRemoveFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedRemoveFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRemoveFileTag.targetId == 55
            assert self.failedRemoveFileTag.targetFileSize == sourceFile.fileSize

        self.failedRemoveFileTag.lock()
        assert self.failedRemoveFileTag.set_target_from_file(sourceFile) == False
        assert self.failedRemoveFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRemoveFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRemoveFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRemoveFileTag.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRemoveFileTag.targetFilePath == "data/updated.txt"
        assert self.failedRemoveFileTag.targetFileName == "updated.txt"
        assert self.failedRemoveFileTag.targetFileSize == 88
        assert self.failedRemoveFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRemoveFileTag.targetId == 43
        assert self.failedRemoveFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRemoveFileTag(
            targetTag="_identity",
            tagAction="remove_identity",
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
            event="failed remove file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRemoveFileTag_identity",
            description="instance of failed remove file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRemoveFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed remove file tag error_identity",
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
                FailedRemoveFileTag.__init_from_dict__(instance.to_dict()),
                FailedRemoveFileTag.__init_from_json__(instance.to_json()),
                FailedRemoveFileTag.__init_from_bytes__(instance.to_bytes())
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
