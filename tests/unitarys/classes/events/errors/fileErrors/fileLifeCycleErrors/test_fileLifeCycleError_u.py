"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileLifeCycleError import *

class Test_fileLifeCycleError_u(unittest.TestCase):
    """
        testing class of the FileLifeCycleError

            attribute:
                fileLifeCycleError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileLifeCycleError = FileLifeCycleError(
            id=1,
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
            eventType="fileLifeCycleError",
            event="file life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileLifeCycleError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileLifeCycleError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileLifeCycleError, FileLifeCycleError)
        assert isinstance(self.fileLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.fileLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.fileLifeCycleError, ClassError)
        assert isinstance(self.fileLifeCycleError, FileError)
        assert isinstance(self.fileLifeCycleError, FileEvent)
        assert isinstance(self.fileLifeCycleError, ClassEvent)
        assert isinstance(self.fileLifeCycleError, Error)
        assert isinstance(self.fileLifeCycleError, Event)
        assert isinstance(self.fileLifeCycleError, MainClass)
        assert isinstance(self.fileLifeCycleError, Exception)

        assert self.fileLifeCycleError.id == 1
        assert self.fileLifeCycleError.targetId == 42
        assert self.fileLifeCycleError.eventType == "fileLifeCycleError"
        assert self.fileLifeCycleError.event == "file life cycle error"
        assert self.fileLifeCycleError.eventCode == 500
        assert self.fileLifeCycleError.classType == "FileLifeCycleError"
        assert self.fileLifeCycleError.className == "FileLifeCycleError"
        assert self.fileLifeCycleError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileLifeCycleError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileLifeCycleError"
        assert defaultErr.event == "file life cycle error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileLifeCycleError"
        assert defaultErr.isConform == True

        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FileLifeCycleError(targetId="bad_int")
        with self.assertRaises(TypeError):
            FileLifeCycleError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileLifeCycleError.to_dict()
        createdError = FileLifeCycleError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "fileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileLifeCycleError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileLifeCycleError.to_json()
        createdError = FileLifeCycleError.__init_from_json__(validJson)

        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, FileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "fileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileLifeCycleError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileLifeCycleError.to_bytes()
        createdError = FileLifeCycleError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, FileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "fileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileLifeCycleError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileLifeCycleError.set_target_from_file, self.fileLifeCycleError.set_target_from_instance):
            self.fileLifeCycleError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileLifeCycleError.targetId == 55
            assert self.fileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.fileLifeCycleError.targetClassName == "CustomFile"
            assert self.fileLifeCycleError.targetClassId == 12
            assert self.fileLifeCycleError.targetClassCode == 0x120
            assert self.fileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.fileLifeCycleError.targetFileName == sourceFile.fileName
            assert self.fileLifeCycleError.targetFileSize == sourceFile.fileSize
            assert self.fileLifeCycleError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileLifeCycleError.targetId == 55
            assert self.fileLifeCycleError.targetFileSize == sourceFile.fileSize

        self.fileLifeCycleError.lock()
        assert self.fileLifeCycleError.set_target_from_file(sourceFile) == False
        assert self.fileLifeCycleError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileLifeCycleError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileLifeCycleError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileLifeCycleError.targetFilePath == "data/updated.txt"
        assert self.fileLifeCycleError.targetFileName == "updated.txt"
        assert self.fileLifeCycleError.targetFileSize == 88
        assert self.fileLifeCycleError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileLifeCycleError.targetId == 43
        assert self.fileLifeCycleError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileLifeCycleError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileLifeCycleError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileLifeCycleError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileLifeCycleError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileLifeCycleError, attrName, new=badValue):
                assert self.fileLifeCycleError.check_attributes_conformity() == False
                assert self.fileLifeCycleError.to_dict() == {}
                assert str(self.fileLifeCycleError) == "class not conform"

        with patch.object(ClassLifeCycleError, 'check_attributes_conformity', return_value=False):
            assert self.fileLifeCycleError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileLifeCycleError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileLifeCycleError.to_dict()
        checksum = self.fileLifeCycleError.checksum

        assert self.fileLifeCycleError.update(False) == False
        assert self.fileLifeCycleError.update({"unknownOnly": 123}) == False
        assert self.fileLifeCycleError.from_dict(False) == False
        assert self.fileLifeCycleError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassLifeCycleError, 'from_dict', return_value=False):
            assert self.fileLifeCycleError.from_dict(data) == False

        with patch.object(ClassLifeCycleError, 'to_dict', return_value=False):
            assert self.fileLifeCycleError.to_dict() == {}

        assert self.fileLifeCycleError.checksum == checksum

        self.fileLifeCycleError.lock()
        checksum = self.fileLifeCycleError.checksum
        assert self.fileLifeCycleError.update({"targetFileSize": 999}) == False
        assert self.fileLifeCycleError.from_dict(data) == False
        assert self.fileLifeCycleError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileLifeCycleError(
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
            eventType="fileLifeCycleError_identity",
            event="file life cycle error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLifeCycleError_identity",
            description="instance of file life cycle error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file life cycle error of the core_identity",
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
                FileLifeCycleError.__init_from_dict__(instance.to_dict()),
                FileLifeCycleError.__init_from_json__(instance.to_json()),
                FileLifeCycleError.__init_from_bytes__(instance.to_bytes())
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
