"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileUnlockedError import *

class Test_bytesFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the BytesFileUnlockedError

            attribute:
                bytesFileUnlockedError: class to test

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
        self.bytesFileUnlockedError = BytesFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileStateError",
            event="bytes file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileUnlockedError, BytesFileUnlockedError)
        assert isinstance(self.bytesFileUnlockedError, FileStateError)
        assert isinstance(self.bytesFileUnlockedError, ClassStateError)
        assert isinstance(self.bytesFileUnlockedError, ClassStateEvent)
        assert isinstance(self.bytesFileUnlockedError, ClassError)
        assert isinstance(self.bytesFileUnlockedError, BytesFileError)
        assert isinstance(self.bytesFileUnlockedError, BytesFileEvent)
        assert isinstance(self.bytesFileUnlockedError, ClassEvent)
        assert isinstance(self.bytesFileUnlockedError, Error)
        assert isinstance(self.bytesFileUnlockedError, Event)
        assert isinstance(self.bytesFileUnlockedError, MainClass)
        assert isinstance(self.bytesFileUnlockedError, Exception)

        assert self.bytesFileUnlockedError.id == 1
        assert self.bytesFileUnlockedError.stateName == "readOnly"
        assert self.bytesFileUnlockedError.oldState == "False"
        assert self.bytesFileUnlockedError.newState == "True"
        assert self.bytesFileUnlockedError.targetId == 42
        assert self.bytesFileUnlockedError.eventType == "bytesFileStateError"
        assert self.bytesFileUnlockedError.event == "bytes file unlocked error"
        assert self.bytesFileUnlockedError.eventCode == 409
        assert self.bytesFileUnlockedError.classType == "BytesFileUnlockedError"
        assert self.bytesFileUnlockedError.className == "BytesFileUnlockedError"
        assert self.bytesFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "bytes file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            BytesFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileUnlockedError.to_dict()
        createdError = BytesFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileUnlockedError.to_json()
        createdError = BytesFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileUnlockedError.to_bytes()
        createdError = BytesFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileUnlockedError.set_target_from_file, self.bytesFileUnlockedError.set_target_from_instance):
            self.bytesFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUnlockedError.targetId == 55
            assert self.bytesFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUnlockedError.targetClassName == "CustomFile"
            assert self.bytesFileUnlockedError.targetClassId == 12
            assert self.bytesFileUnlockedError.targetClassCode == 0x120
            assert self.bytesFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.bytesFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileUnlockedError.targetId == 55
            assert self.bytesFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.bytesFileUnlockedError.lock()
        assert self.bytesFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.bytesFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileUnlockedError.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileUnlockedError.targetFilePath == "data/updated.bin"
        assert self.bytesFileUnlockedError.targetFileName == "updated.bin"
        assert self.bytesFileUnlockedError.targetFileSize == 88
        assert self.bytesFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileUnlockedError.targetId == 43
        assert self.bytesFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of bytes file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file unlocked error_identity",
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
                BytesFileUnlockedError.__init_from_dict__(instance.to_dict()),
                BytesFileUnlockedError.__init_from_json__(instance.to_json()),
                BytesFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFileUnlockedError, FileEvent)
        assert isinstance(self.bytesFileUnlockedError, FileError)
        assert isinstance(self.bytesFileUnlockedError, FileStateError)
        assert isinstance(self.bytesFileUnlockedError, FileUnlockedError)
        assert isinstance(self.bytesFileUnlockedError, BytesFileEvent)
        assert isinstance(self.bytesFileUnlockedError, BytesFileError)
        assert isinstance(self.bytesFileUnlockedError, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileUnlockedError.set_target_from_file, self.bytesFileUnlockedError.set_target_from_instance):
            self.bytesFileUnlockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesFileUnlockedError.targetBytesIsAnalyzed == True
            assert self.bytesFileUnlockedError.targetBytesFormat == "png"
            assert self.bytesFileUnlockedError.targetBytesIsBinary == True

            checksum = self.bytesFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileUnlockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileUnlockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileUnlockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileUnlockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileUnlockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileUnlockedError, attrName, newValue)
            assert getattr(self.bytesFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileUnlockedError, attrName, badValue)

            assert getattr(self.bytesFileUnlockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileUnlockedError, attrName)
            assert getattr(self.bytesFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileUnlockedError.check_attributes_conformity() == False
            assert self.bytesFileUnlockedError.to_dict() == {}
            assert str(self.bytesFileUnlockedError) == "class not conform"

            setattr(self.bytesFileUnlockedError, f"_{attrName}", goodValue)
            assert self.bytesFileUnlockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileUnlockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileUnlockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileUnlockedError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileUnlockedError.to_dict()
        checksum = self.bytesFileUnlockedError.checksum

        assert self.bytesFileUnlockedError.update("not_a_dict") == False
        assert self.bytesFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.bytesFileUnlockedError.from_dict("not_a_dict") == False
        assert self.bytesFileUnlockedError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUnlockedError.checksum == checksum

        with mock.patch.object(FileUnlockedError, "to_dict", return_value=False):
            assert self.bytesFileUnlockedError.to_dict() == {}
        with mock.patch.object(FileUnlockedError, "from_dict", return_value=False):
            assert self.bytesFileUnlockedError.from_dict(data) == False
        with mock.patch.object(FileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileUnlockedError.check_attributes_conformity() == False

        self.bytesFileUnlockedError.lock()
        assert self.bytesFileUnlockedError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUnlockedError.from_dict(data) == False
