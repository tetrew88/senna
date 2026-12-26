"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedDisableFile import *

class Test_failedDisableFile_u(unittest.TestCase):
    """
        testing class of the FailedDisableFile

            attribute:
                failedDisableFile: class to test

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
        self.failedDisableFile = FailedDisableFile(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            event="failed disable file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDisableFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDisableFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDisableFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDisableFile, FailedDisableFile)
        assert isinstance(self.failedDisableFile, FileStateError)
        assert isinstance(self.failedDisableFile, ClassStateError)
        assert isinstance(self.failedDisableFile, ClassStateEvent)
        assert isinstance(self.failedDisableFile, ClassError)
        assert isinstance(self.failedDisableFile, FileError)
        assert isinstance(self.failedDisableFile, FileEvent)
        assert isinstance(self.failedDisableFile, ClassEvent)
        assert isinstance(self.failedDisableFile, Error)
        assert isinstance(self.failedDisableFile, Event)
        assert isinstance(self.failedDisableFile, MainClass)
        assert isinstance(self.failedDisableFile, Exception)

        assert self.failedDisableFile.id == 1
        assert self.failedDisableFile.stateName == "isActive"
        assert self.failedDisableFile.oldState == "True"
        assert self.failedDisableFile.newState == "False"
        assert self.failedDisableFile.targetId == 42
        assert self.failedDisableFile.eventType == "fileStateError"
        assert self.failedDisableFile.event == "failed disable file"
        assert self.failedDisableFile.eventCode == 500
        assert self.failedDisableFile.classType == "FailedDisableFile"
        assert self.failedDisableFile.className == "FailedDisableFile"
        assert self.failedDisableFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDisableFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileStateError"
        assert defaultErr.event == "failed disable file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDisableFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDisableFile):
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
            FailedDisableFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedDisableFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedDisableFile(newState=123)
        with self.assertRaises(TypeError):
            FailedDisableFile(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDisableFile.to_dict()
        createdError = FailedDisableFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDisableFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDisableFile.to_json()
        createdError = FailedDisableFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDisableFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDisableFile.to_bytes()
        createdError = FailedDisableFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDisableFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDisableFile.set_target_from_file, self.failedDisableFile.set_target_from_instance):
            self.failedDisableFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDisableFile.targetId == 55
            assert self.failedDisableFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableFile.targetClassName == "CustomFile"
            assert self.failedDisableFile.targetClassId == 12
            assert self.failedDisableFile.targetClassCode == 0x120
            assert self.failedDisableFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableFile.targetFileName == sourceFile.fileName
            assert self.failedDisableFile.targetFileSize == sourceFile.fileSize
            assert self.failedDisableFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDisableFile.targetId == 55
            assert self.failedDisableFile.targetFileSize == sourceFile.fileSize

        self.failedDisableFile.lock()
        assert self.failedDisableFile.set_target_from_file(sourceFile) == False
        assert self.failedDisableFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDisableFile.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDisableFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDisableFile.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDisableFile.targetFilePath == "data/updated.txt"
        assert self.failedDisableFile.targetFileName == "updated.txt"
        assert self.failedDisableFile.targetFileSize == 88
        assert self.failedDisableFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDisableFile.targetId == 43
        assert self.failedDisableFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDisableFile(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="failed disable file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDisableFile_identity",
            description="instance of failed disable file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDisableFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed disable file error_identity",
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
                FailedDisableFile.__init_from_dict__(instance.to_dict()),
                FailedDisableFile.__init_from_json__(instance.to_json()),
                FailedDisableFile.__init_from_bytes__(instance.to_bytes())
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
