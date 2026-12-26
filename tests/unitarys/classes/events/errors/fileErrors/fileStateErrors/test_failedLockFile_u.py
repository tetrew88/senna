"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedLockFile import *

class Test_failedLockFile_u(unittest.TestCase):
    """
        testing class of the FailedLockFile

            attribute:
                failedLockFile: class to test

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
        self.failedLockFile = FailedLockFile(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="fileStateError",
            event="failed lock file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLockFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLockFile, FailedLockFile)
        assert isinstance(self.failedLockFile, FileStateError)
        assert isinstance(self.failedLockFile, ClassStateError)
        assert isinstance(self.failedLockFile, ClassStateEvent)
        assert isinstance(self.failedLockFile, ClassError)
        assert isinstance(self.failedLockFile, FileError)
        assert isinstance(self.failedLockFile, FileEvent)
        assert isinstance(self.failedLockFile, ClassEvent)
        assert isinstance(self.failedLockFile, Error)
        assert isinstance(self.failedLockFile, Event)
        assert isinstance(self.failedLockFile, MainClass)
        assert isinstance(self.failedLockFile, Exception)

        assert self.failedLockFile.id == 1
        assert self.failedLockFile.stateName == "readOnly"
        assert self.failedLockFile.oldState == "False"
        assert self.failedLockFile.newState == "True"
        assert self.failedLockFile.targetId == 42
        assert self.failedLockFile.eventType == "fileStateError"
        assert self.failedLockFile.event == "failed lock file"
        assert self.failedLockFile.eventCode == 500
        assert self.failedLockFile.classType == "FailedLockFile"
        assert self.failedLockFile.className == "FailedLockFile"
        assert self.failedLockFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileStateError"
        assert defaultErr.event == "failed lock file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedLockFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockFile(newState=123)
        with self.assertRaises(TypeError):
            FailedLockFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockFile.to_dict()
        createdError = FailedLockFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockFile.to_json()
        createdError = FailedLockFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockFile.to_bytes()
        createdError = FailedLockFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLockFile.set_target_from_file, self.failedLockFile.set_target_from_instance):
            self.failedLockFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLockFile.targetId == 55
            assert self.failedLockFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockFile.targetClassName == "CustomFile"
            assert self.failedLockFile.targetClassId == 12
            assert self.failedLockFile.targetClassCode == 0x120
            assert self.failedLockFile.targetFilePath == sourceFile.filePath
            assert self.failedLockFile.targetFileName == sourceFile.fileName
            assert self.failedLockFile.targetFileSize == sourceFile.fileSize
            assert self.failedLockFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLockFile.targetId == 55
            assert self.failedLockFile.targetFileSize == sourceFile.fileSize

        self.failedLockFile.lock()
        assert self.failedLockFile.set_target_from_file(sourceFile) == False
        assert self.failedLockFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLockFile.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLockFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLockFile.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedLockFile.targetFilePath == "data/updated.txt"
        assert self.failedLockFile.targetFileName == "updated.txt"
        assert self.failedLockFile.targetFileSize == 88
        assert self.failedLockFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLockFile.targetId == 43
        assert self.failedLockFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLockFile(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed lock file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLockFile_identity",
            description="instance of failed lock file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed lock file error_identity",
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
                FailedLockFile.__init_from_dict__(instance.to_dict()),
                FailedLockFile.__init_from_json__(instance.to_json()),
                FailedLockFile.__init_from_bytes__(instance.to_bytes())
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
