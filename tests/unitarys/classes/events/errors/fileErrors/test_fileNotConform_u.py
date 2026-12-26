"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileNotConform import *

class Test_fileNotConform_u(unittest.TestCase):
    """
        testing class of the FileNotConform

            attribute:
                fileNotConform: class to test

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
        self.fileNotConform = FileNotConform(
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
            eventType="fileError",
            event="file not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="FileNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileNotConform, FileNotConform)
        assert isinstance(self.fileNotConform, ClassNotConform)
        assert isinstance(self.fileNotConform, FileError)
        assert isinstance(self.fileNotConform, FileEvent)
        assert isinstance(self.fileNotConform, ClassError)
        assert isinstance(self.fileNotConform, ClassEvent)
        assert isinstance(self.fileNotConform, Error)
        assert isinstance(self.fileNotConform, Event)
        assert isinstance(self.fileNotConform, MainClass)
        assert isinstance(self.fileNotConform, Exception)

        assert self.fileNotConform.id == 1
        assert self.fileNotConform.targetId == 42
        assert self.fileNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.fileNotConform.eventType == "fileError"
        assert self.fileNotConform.event == "file not conform"
        assert self.fileNotConform.eventCode == 422
        assert self.fileNotConform.classType == "FileNotConform"
        assert self.fileNotConform.className == "FileNotConform"
        assert self.fileNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileError"
        assert defaultErr.event == "file not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "FileNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(FileNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FileNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            FileNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            FileNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileNotConform.to_dict()
        createdError = FileNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, FileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "fileError"
        assert createdError.event == "file not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileNotConform.to_json()
        createdError = FileNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, FileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FileError)
        assert createdError.eventType == "fileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileNotConform.to_bytes()
        createdError = FileNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FileError)
        assert createdError.eventType == "fileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileNotConform.set_target_from_file, self.fileNotConform.set_target_from_instance):
            self.fileNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileNotConform.targetId == 55
            assert self.fileNotConform.targetClassUuid == sourceFile.uuid
            assert self.fileNotConform.targetClassName == "CustomFile"
            assert self.fileNotConform.targetClassId == 12
            assert self.fileNotConform.targetClassCode == 0x120
            assert self.fileNotConform.targetFilePath == sourceFile.filePath
            assert self.fileNotConform.targetFileName == sourceFile.fileName
            assert self.fileNotConform.targetFileSize == sourceFile.fileSize
            assert self.fileNotConform.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileNotConform.targetId == 55
            assert self.fileNotConform.targetFileSize == sourceFile.fileSize

        self.fileNotConform.lock()
        assert self.fileNotConform.set_target_from_file(sourceFile) == False
        assert self.fileNotConform.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileNotConform.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileNotConform.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileNotConform.targetFilePath == "data/updated.txt"
        assert self.fileNotConform.targetFileName == "updated.txt"
        assert self.fileNotConform.targetFileSize == 88
        assert self.fileNotConform.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileNotConform.targetId == 43
        assert self.fileNotConform.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileNotConform(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileNotConform(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileNotConform(targetFileName=123)
        with self.assertRaises(TypeError):
            FileNotConform(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileNotConform, attrName, new=badValue):
                assert self.fileNotConform.check_attributes_conformity() == False
                assert self.fileNotConform.to_dict() == {}
                assert str(self.fileNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.fileNotConform.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileNotConform)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileNotConform.to_dict()
        checksum = self.fileNotConform.checksum

        assert self.fileNotConform.update(False) == False
        assert self.fileNotConform.update({"unknownOnly": 123}) == False
        assert self.fileNotConform.from_dict(False) == False
        assert self.fileNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(ClassNotConform, 'from_dict', return_value=False):
            assert self.fileNotConform.from_dict(data) == False

        with patch.object(ClassNotConform, 'to_dict', return_value=False):
            assert self.fileNotConform.to_dict() == {}

        assert self.fileNotConform.checksum == checksum

        self.fileNotConform.lock()
        checksum = self.fileNotConform.checksum
        assert self.fileNotConform.update({"targetFileSize": 999}) == False
        assert self.fileNotConform.from_dict(data) == False
        assert self.fileNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileNotConform(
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
            eventType="fileError_identity",
            event="file not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileNotConform_identity",
            description="instance of file not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file not conform error_identity",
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
                FileNotConform.__init_from_dict__(instance.to_dict()),
                FileNotConform.__init_from_json__(instance.to_json()),
                FileNotConform.__init_from_bytes__(instance.to_bytes())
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
