"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileLockedError import *

class Test_bytesFileLockedError_u(unittest.TestCase):
    """
        testing class of the BytesFileLockedError

            attribute:
                bytesFileLockedError: class to test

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
        self.bytesFileLockedError = BytesFileLockedError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="bytes file locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileLockedError, BytesFileLockedError)
        assert isinstance(self.bytesFileLockedError, FileStateError)
        assert isinstance(self.bytesFileLockedError, ClassStateError)
        assert isinstance(self.bytesFileLockedError, ClassStateEvent)
        assert isinstance(self.bytesFileLockedError, ClassError)
        assert isinstance(self.bytesFileLockedError, BytesFileError)
        assert isinstance(self.bytesFileLockedError, BytesFileEvent)
        assert isinstance(self.bytesFileLockedError, ClassEvent)
        assert isinstance(self.bytesFileLockedError, Error)
        assert isinstance(self.bytesFileLockedError, Event)
        assert isinstance(self.bytesFileLockedError, MainClass)
        assert isinstance(self.bytesFileLockedError, Exception)

        assert self.bytesFileLockedError.id == 1
        assert self.bytesFileLockedError.stateName == "readOnly"
        assert self.bytesFileLockedError.oldState == "True"
        assert self.bytesFileLockedError.newState == "False"
        assert self.bytesFileLockedError.targetId == 42
        assert self.bytesFileLockedError.eventType == "bytesFileStateError"
        assert self.bytesFileLockedError.event == "bytes file locked error"
        assert self.bytesFileLockedError.eventCode == 423
        assert self.bytesFileLockedError.classType == "BytesFileLockedError"
        assert self.bytesFileLockedError.className == "BytesFileLockedError"
        assert self.bytesFileLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "bytes file locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFileLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileLockedError):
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
            BytesFileLockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileLockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileLockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesFileLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileLockedError.to_dict()
        createdError = BytesFileLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileLockedError.to_json()
        createdError = BytesFileLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileLockedError.to_bytes()
        createdError = BytesFileLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileLockedError.set_target_from_file, self.bytesFileLockedError.set_target_from_instance):
            self.bytesFileLockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileLockedError.targetId == 55
            assert self.bytesFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileLockedError.targetClassName == "CustomFile"
            assert self.bytesFileLockedError.targetClassId == 12
            assert self.bytesFileLockedError.targetClassCode == 0x120
            assert self.bytesFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesFileLockedError.targetFileName == sourceFile.fileName
            assert self.bytesFileLockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesFileLockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileLockedError.targetId == 55
            assert self.bytesFileLockedError.targetFileSize == sourceFile.fileSize

        self.bytesFileLockedError.lock()
        assert self.bytesFileLockedError.set_target_from_file(sourceFile) == False
        assert self.bytesFileLockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileLockedError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileLockedError.update({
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
        assert self.bytesFileLockedError.targetFilePath == "data/updated.bin"
        assert self.bytesFileLockedError.targetFileName == "updated.bin"
        assert self.bytesFileLockedError.targetFileSize == 88
        assert self.bytesFileLockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileLockedError.targetId == 43
        assert self.bytesFileLockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileLockedError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="bytes file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of bytes file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file locked error_identity",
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
                BytesFileLockedError.__init_from_dict__(instance.to_dict()),
                BytesFileLockedError.__init_from_json__(instance.to_json()),
                BytesFileLockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileLockedError, FileEvent)
        assert isinstance(self.bytesFileLockedError, FileError)
        assert isinstance(self.bytesFileLockedError, FileStateError)
        assert isinstance(self.bytesFileLockedError, FileLockedError)
        assert isinstance(self.bytesFileLockedError, BytesFileEvent)
        assert isinstance(self.bytesFileLockedError, BytesFileError)
        assert isinstance(self.bytesFileLockedError, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileLockedError.set_target_from_file, self.bytesFileLockedError.set_target_from_instance):
            self.bytesFileLockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesFileLockedError.targetBytesIsAnalyzed == True
            assert self.bytesFileLockedError.targetBytesFormat == "png"
            assert self.bytesFileLockedError.targetBytesIsBinary == True

            checksum = self.bytesFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileLockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileLockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileLockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileLockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileLockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileLockedError, attrName, newValue)
            assert getattr(self.bytesFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileLockedError, attrName, badValue)

            assert getattr(self.bytesFileLockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileLockedError, attrName)
            assert getattr(self.bytesFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesFileLockedError.check_attributes_conformity() == False
            assert self.bytesFileLockedError.to_dict() == {}
            assert str(self.bytesFileLockedError) == "class not conform"

            setattr(self.bytesFileLockedError, f"_{attrName}", goodValue)
            assert self.bytesFileLockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileLockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileLockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileLockedError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileLockedError.to_dict()
        checksum = self.bytesFileLockedError.checksum

        assert self.bytesFileLockedError.update("not_a_dict") == False
        assert self.bytesFileLockedError.update({"unknownKey": 1}) == False
        assert self.bytesFileLockedError.from_dict("not_a_dict") == False
        assert self.bytesFileLockedError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileLockedError.checksum == checksum

        with mock.patch.object(FileLockedError, "to_dict", return_value=False):
            assert self.bytesFileLockedError.to_dict() == {}
        with mock.patch.object(FileLockedError, "from_dict", return_value=False):
            assert self.bytesFileLockedError.from_dict(data) == False
        with mock.patch.object(FileLockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesFileLockedError.check_attributes_conformity() == False

        self.bytesFileLockedError.lock()
        assert self.bytesFileLockedError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileLockedError.from_dict(data) == False
