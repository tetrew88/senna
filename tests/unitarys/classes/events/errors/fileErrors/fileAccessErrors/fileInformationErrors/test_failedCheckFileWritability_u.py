"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileWritability import *

class Test_failedCheckFileWritability_u(unittest.TestCase):
    """
        testing class of the FailedCheckFileWritability

            attribute:
                failedCheckFileWritability: class to test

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
        self.failedCheckFileWritability = FailedCheckFileWritability(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            event="failed check file writability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckFileWritability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckFileWritability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileWritabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckFileWritability, FailedCheckFileWritability)
        assert isinstance(self.failedCheckFileWritability, FileInformationError)
        assert isinstance(self.failedCheckFileWritability, FileAccessError)
        assert isinstance(self.failedCheckFileWritability, ClassAccessError)
        assert isinstance(self.failedCheckFileWritability, ClassAccessEvent)
        assert isinstance(self.failedCheckFileWritability, ClassError)
        assert isinstance(self.failedCheckFileWritability, FileError)
        assert isinstance(self.failedCheckFileWritability, FileEvent)
        assert isinstance(self.failedCheckFileWritability, ClassEvent)
        assert isinstance(self.failedCheckFileWritability, Error)
        assert isinstance(self.failedCheckFileWritability, Event)
        assert isinstance(self.failedCheckFileWritability, MainClass)
        assert isinstance(self.failedCheckFileWritability, Exception)

        assert self.failedCheckFileWritability.id == 1
        assert self.failedCheckFileWritability.accessorName == "testAccessor"
        assert self.failedCheckFileWritability.accessType == "check"
        assert self.failedCheckFileWritability.targetId == 42
        assert self.failedCheckFileWritability.eventType == "fileInformationError"
        assert self.failedCheckFileWritability.event == "failed check file writability"
        assert self.failedCheckFileWritability.eventCode == 500
        assert self.failedCheckFileWritability.classType == "FailedCheckFileWritability"
        assert self.failedCheckFileWritability.className == "FailedCheckFileWritability"
        assert self.failedCheckFileWritability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckFileWritability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileInformationError"
        assert defaultErr.event == "failed check file writability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckFileWritability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckFileWritability):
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
            FailedCheckFileWritability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckFileWritability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckFileWritability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckFileWritability.to_dict()
        createdError = FailedCheckFileWritability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckFileWritability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckFileWritability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckFileWritability.to_json()
        createdError = FailedCheckFileWritability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckFileWritability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckFileWritability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckFileWritability.to_bytes()
        createdError = FailedCheckFileWritability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckFileWritability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "fileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckFileWritability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckFileWritability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckFileWritability.set_target_from_file, self.failedCheckFileWritability.set_target_from_instance):
            self.failedCheckFileWritability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckFileWritability.targetId == 55
            assert self.failedCheckFileWritability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckFileWritability.targetClassName == "CustomFile"
            assert self.failedCheckFileWritability.targetClassId == 12
            assert self.failedCheckFileWritability.targetClassCode == 0x120
            assert self.failedCheckFileWritability.targetFilePath == sourceFile.filePath
            assert self.failedCheckFileWritability.targetFileName == sourceFile.fileName
            assert self.failedCheckFileWritability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckFileWritability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckFileWritability.targetId == 55
            assert self.failedCheckFileWritability.targetFileSize == sourceFile.fileSize

        self.failedCheckFileWritability.lock()
        assert self.failedCheckFileWritability.set_target_from_file(sourceFile) == False
        assert self.failedCheckFileWritability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckFileWritability.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckFileWritability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckFileWritability.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckFileWritability.targetFilePath == "data/updated.txt"
        assert self.failedCheckFileWritability.targetFileName == "updated.txt"
        assert self.failedCheckFileWritability.targetFileSize == 88
        assert self.failedCheckFileWritability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckFileWritability.targetId == 43
        assert self.failedCheckFileWritability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckFileWritability(
            accessorName="_identity",
            accessType="check_identity",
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
            event="failed check file writability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileWritability_identity",
            description="instance of failed check file writability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileWritability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check file writability error_identity",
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
                FailedCheckFileWritability.__init_from_dict__(instance.to_dict()),
                FailedCheckFileWritability.__init_from_json__(instance.to_json()),
                FailedCheckFileWritability.__init_from_bytes__(instance.to_bytes())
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
