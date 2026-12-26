"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileActiveError import *

class Test_fileActiveError_u(unittest.TestCase):
    """
        testing class of the FileActiveError

            attribute:
                fileActiveError: class to test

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
        self.fileActiveError = FileActiveError(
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
            event="file active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileActiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileActiveError, FileActiveError)
        assert isinstance(self.fileActiveError, FileStateError)
        assert isinstance(self.fileActiveError, ClassStateError)
        assert isinstance(self.fileActiveError, ClassStateEvent)
        assert isinstance(self.fileActiveError, ClassError)
        assert isinstance(self.fileActiveError, FileError)
        assert isinstance(self.fileActiveError, FileEvent)
        assert isinstance(self.fileActiveError, ClassEvent)
        assert isinstance(self.fileActiveError, Error)
        assert isinstance(self.fileActiveError, Event)
        assert isinstance(self.fileActiveError, MainClass)
        assert isinstance(self.fileActiveError, Exception)

        assert self.fileActiveError.id == 1
        assert self.fileActiveError.stateName == "isActive"
        assert self.fileActiveError.oldState == "True"
        assert self.fileActiveError.newState == "False"
        assert self.fileActiveError.targetId == 42
        assert self.fileActiveError.eventType == "fileStateError"
        assert self.fileActiveError.event == "file active error"
        assert self.fileActiveError.eventCode == 409
        assert self.fileActiveError.classType == "FileActiveError"
        assert self.fileActiveError.className == "FileActiveError"
        assert self.fileActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileStateError"
        assert defaultErr.event == "file active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(FileActiveError):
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
            FileActiveError(stateName=123)
        with self.assertRaises(TypeError):
            FileActiveError(oldState=123)
        with self.assertRaises(TypeError):
            FileActiveError(newState=123)
        with self.assertRaises(TypeError):
            FileActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileActiveError.to_dict()
        createdError = FileActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileActiveError)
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
            FileActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileActiveError.to_json()
        createdError = FileActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, FileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileActiveError.to_bytes()
        createdError = FileActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileActiveError.set_target_from_file, self.fileActiveError.set_target_from_instance):
            self.fileActiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileActiveError.targetId == 55
            assert self.fileActiveError.targetClassUuid == sourceFile.uuid
            assert self.fileActiveError.targetClassName == "CustomFile"
            assert self.fileActiveError.targetClassId == 12
            assert self.fileActiveError.targetClassCode == 0x120
            assert self.fileActiveError.targetFilePath == sourceFile.filePath
            assert self.fileActiveError.targetFileName == sourceFile.fileName
            assert self.fileActiveError.targetFileSize == sourceFile.fileSize
            assert self.fileActiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileActiveError.targetId == 55
            assert self.fileActiveError.targetFileSize == sourceFile.fileSize

        self.fileActiveError.lock()
        assert self.fileActiveError.set_target_from_file(sourceFile) == False
        assert self.fileActiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileActiveError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileActiveError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileActiveError.targetFilePath == "data/updated.txt"
        assert self.fileActiveError.targetFileName == "updated.txt"
        assert self.fileActiveError.targetFileSize == 88
        assert self.fileActiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileActiveError.targetId == 43
        assert self.fileActiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileActiveError(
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
            event="file active error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileActiveError_identity",
            description="instance of file active error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file active error_identity",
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
                FileActiveError.__init_from_dict__(instance.to_dict()),
                FileActiveError.__init_from_json__(instance.to_json()),
                FileActiveError.__init_from_bytes__(instance.to_bytes())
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
