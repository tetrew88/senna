"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.fileStateError import *

class Test_fileStateError_u(unittest.TestCase):
    """
        testing class of the FileStateError

            attribute:
                fileStateError: class to test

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
        self.fileStateError = FileStateError(
            id=1,
            stateName="readOnly",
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
            event="file state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="FileStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileStateError, FileStateError)
        assert isinstance(self.fileStateError, ClassStateError)
        assert isinstance(self.fileStateError, ClassStateEvent)
        assert isinstance(self.fileStateError, ClassError)
        assert isinstance(self.fileStateError, FileError)
        assert isinstance(self.fileStateError, FileEvent)
        assert isinstance(self.fileStateError, ClassEvent)
        assert isinstance(self.fileStateError, Error)
        assert isinstance(self.fileStateError, Event)
        assert isinstance(self.fileStateError, MainClass)
        assert isinstance(self.fileStateError, Exception)

        assert self.fileStateError.id == 1
        assert self.fileStateError.stateName == "readOnly"
        assert self.fileStateError.oldState == "True"
        assert self.fileStateError.newState == "False"
        assert self.fileStateError.targetId == 42
        assert self.fileStateError.eventType == "fileStateError"
        assert self.fileStateError.event == "file state error"
        assert self.fileStateError.classType == "FileStateError"
        assert self.fileStateError.className == "FileStateError"
        assert self.fileStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileStateError"
        assert defaultErr.event == "file state error"
        assert defaultErr.classType == "FileStateError"
        assert defaultErr.isConform == True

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
            FileStateError(stateName=123)
        with self.assertRaises(TypeError):
            FileStateError(oldState=123)
        with self.assertRaises(TypeError):
            FileStateError(newState=123)
        with self.assertRaises(TypeError):
            FileStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileStateError.to_dict()
        createdError = FileStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileStateError.to_json()
        createdError = FileStateError.__init_from_json__(validJson)

        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, FileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileStateError.to_bytes()
        createdError = FileStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, FileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "fileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileStateError.set_target_from_file, self.fileStateError.set_target_from_instance):
            self.fileStateError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileStateError.targetId == 55
            assert self.fileStateError.targetClassUuid == sourceFile.uuid
            assert self.fileStateError.targetClassName == "CustomFile"
            assert self.fileStateError.targetClassId == 12
            assert self.fileStateError.targetClassCode == 0x120
            assert self.fileStateError.targetFilePath == sourceFile.filePath
            assert self.fileStateError.targetFileName == sourceFile.fileName
            assert self.fileStateError.targetFileSize == sourceFile.fileSize
            assert self.fileStateError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileStateError.targetId == 55
            assert self.fileStateError.targetFileSize == sourceFile.fileSize

        self.fileStateError.lock()
        assert self.fileStateError.set_target_from_file(sourceFile) == False
        assert self.fileStateError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileStateError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileStateError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileStateError.targetFilePath == "data/updated.txt"
        assert self.fileStateError.targetFileName == "updated.txt"
        assert self.fileStateError.targetFileSize == 88
        assert self.fileStateError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileStateError.targetId == 43
        assert self.fileStateError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileStateError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileStateError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileStateError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileStateError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileStateError, attrName, new=badValue):
                assert self.fileStateError.check_attributes_conformity() == False
                assert self.fileStateError.to_dict() == {}
                assert str(self.fileStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.fileStateError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileStateError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileStateError.to_dict()
        checksum = self.fileStateError.checksum

        assert self.fileStateError.update(False) == False
        assert self.fileStateError.update({"unknownOnly": 123}) == False
        assert self.fileStateError.from_dict(False) == False
        assert self.fileStateError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStateError, 'from_dict', return_value=False):
            assert self.fileStateError.from_dict(data) == False

        with patch.object(ClassStateError, 'to_dict', return_value=False):
            assert self.fileStateError.to_dict() == {}

        assert self.fileStateError.checksum == checksum

        self.fileStateError.lock()
        checksum = self.fileStateError.checksum
        assert self.fileStateError.update({"targetFileSize": 999}) == False
        assert self.fileStateError.from_dict(data) == False
        assert self.fileStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="file state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateError_identity",
            description="instance of file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file state error of the core_identity",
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
                FileStateError.__init_from_dict__(instance.to_dict()),
                FileStateError.__init_from_json__(instance.to_json()),
                FileStateError.__init_from_bytes__(instance.to_bytes())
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
