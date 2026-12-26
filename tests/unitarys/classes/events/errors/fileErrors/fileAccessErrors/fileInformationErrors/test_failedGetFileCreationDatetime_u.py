"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileCreationDatetime import *

class Test_failedGetFileCreationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetFileCreationDatetime

            attribute:
                failedGetFileCreationDatetime: class to test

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
        self.failedGetFileCreationDatetime = FailedGetFileCreationDatetime(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="fileInformationError",
            event="failed get file creation datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetFileCreationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetFileCreationDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileCreationDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetFileCreationDatetime, FailedGetFileCreationDatetime)
        assert isinstance(self.failedGetFileCreationDatetime, FileInformationError)
        assert isinstance(self.failedGetFileCreationDatetime, FileAccessError)
        assert isinstance(self.failedGetFileCreationDatetime, ClassAccessError)
        assert isinstance(self.failedGetFileCreationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetFileCreationDatetime, ClassError)
        assert isinstance(self.failedGetFileCreationDatetime, FileError)
        assert isinstance(self.failedGetFileCreationDatetime, FileEvent)
        assert isinstance(self.failedGetFileCreationDatetime, ClassEvent)
        assert isinstance(self.failedGetFileCreationDatetime, Error)
        assert isinstance(self.failedGetFileCreationDatetime, Event)
        assert isinstance(self.failedGetFileCreationDatetime, MainClass)
        assert isinstance(self.failedGetFileCreationDatetime, Exception)

        assert self.failedGetFileCreationDatetime.id == 1
        assert self.failedGetFileCreationDatetime.accessorName == "testAccessor"
        assert self.failedGetFileCreationDatetime.accessType == "get"
        assert self.failedGetFileCreationDatetime.targetId == 42
        assert self.failedGetFileCreationDatetime.eventType == "fileInformationError"
        assert self.failedGetFileCreationDatetime.event == "failed get file creation datetime"
        assert self.failedGetFileCreationDatetime.eventCode == 500
        assert self.failedGetFileCreationDatetime.classType == "FailedGetFileCreationDatetime"
        assert self.failedGetFileCreationDatetime.className == "FailedGetFileCreationDatetime"
        assert self.failedGetFileCreationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetFileCreationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileInformationError"
        assert defaultErr.event == "failed get file creation datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetFileCreationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetFileCreationDatetime):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedGetFileCreationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetFileCreationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetFileCreationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetFileCreationDatetime.to_dict()
        createdError = FailedGetFileCreationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFileCreationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetFileCreationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetFileCreationDatetime.to_json()
        createdError = FailedGetFileCreationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFileCreationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetFileCreationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetFileCreationDatetime.to_bytes()
        createdError = FailedGetFileCreationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetFileCreationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFileCreationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetFileCreationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetFileCreationDatetime.set_target_from_file, self.failedGetFileCreationDatetime.set_target_from_instance):
            self.failedGetFileCreationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetFileCreationDatetime.targetId == 55
            assert self.failedGetFileCreationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetFileCreationDatetime.targetClassName == "CustomFile"
            assert self.failedGetFileCreationDatetime.targetClassId == 12
            assert self.failedGetFileCreationDatetime.targetClassCode == 0x120
            assert self.failedGetFileCreationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetFileCreationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetFileCreationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetFileCreationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetFileCreationDatetime.targetId == 55
            assert self.failedGetFileCreationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetFileCreationDatetime.lock()
        assert self.failedGetFileCreationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetFileCreationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetFileCreationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetFileCreationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetFileCreationDatetime.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetFileCreationDatetime.targetFilePath == "data/updated.txt"
        assert self.failedGetFileCreationDatetime.targetFileName == "updated.txt"
        assert self.failedGetFileCreationDatetime.targetFileSize == 88
        assert self.failedGetFileCreationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetFileCreationDatetime.targetId == 43
        assert self.failedGetFileCreationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetFileCreationDatetime(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get file creation datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileCreationDatetime_identity",
            description="instance of failed get file creation datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileCreationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get file creation datetime error_identity",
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
                FailedGetFileCreationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetFileCreationDatetime.__init_from_json__(instance.to_json()),
                FailedGetFileCreationDatetime.__init_from_bytes__(instance.to_bytes())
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
