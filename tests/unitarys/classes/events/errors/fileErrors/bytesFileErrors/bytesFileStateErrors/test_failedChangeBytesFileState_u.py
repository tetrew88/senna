"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFileState import *

class Test_failedChangeBytesFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeBytesFileState

            attribute:
                failedChangeBytesFileState: class to test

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
        self.failedChangeBytesFileState = FailedChangeBytesFileState(
            id=1,
            stateName="isActive",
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
            event="failed change bytes file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeBytesFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeBytesFileState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFileStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeBytesFileState, FailedChangeBytesFileState)
        assert isinstance(self.failedChangeBytesFileState, FileStateError)
        assert isinstance(self.failedChangeBytesFileState, ClassStateError)
        assert isinstance(self.failedChangeBytesFileState, ClassStateEvent)
        assert isinstance(self.failedChangeBytesFileState, ClassError)
        assert isinstance(self.failedChangeBytesFileState, BytesFileError)
        assert isinstance(self.failedChangeBytesFileState, BytesFileEvent)
        assert isinstance(self.failedChangeBytesFileState, ClassEvent)
        assert isinstance(self.failedChangeBytesFileState, Error)
        assert isinstance(self.failedChangeBytesFileState, Event)
        assert isinstance(self.failedChangeBytesFileState, MainClass)
        assert isinstance(self.failedChangeBytesFileState, Exception)

        assert self.failedChangeBytesFileState.id == 1
        assert self.failedChangeBytesFileState.stateName == "isActive"
        assert self.failedChangeBytesFileState.oldState == "True"
        assert self.failedChangeBytesFileState.newState == "False"
        assert self.failedChangeBytesFileState.targetId == 42
        assert self.failedChangeBytesFileState.eventType == "bytesFileStateError"
        assert self.failedChangeBytesFileState.event == "failed change bytes file state"
        assert self.failedChangeBytesFileState.eventCode == 500
        assert self.failedChangeBytesFileState.classType == "FailedChangeBytesFileState"
        assert self.failedChangeBytesFileState.className == "FailedChangeBytesFileState"
        assert self.failedChangeBytesFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeBytesFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "failed change bytes file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeBytesFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeBytesFileState):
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
            FailedChangeBytesFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeBytesFileState.to_dict()
        createdError = FailedChangeBytesFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeBytesFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeBytesFileState.to_json()
        createdError = FailedChangeBytesFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeBytesFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeBytesFileState.to_bytes()
        createdError = FailedChangeBytesFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeBytesFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeBytesFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeBytesFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeBytesFileState.set_target_from_file, self.failedChangeBytesFileState.set_target_from_instance):
            self.failedChangeBytesFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesFileState.targetId == 55
            assert self.failedChangeBytesFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesFileState.targetClassName == "CustomFile"
            assert self.failedChangeBytesFileState.targetClassId == 12
            assert self.failedChangeBytesFileState.targetClassCode == 0x120
            assert self.failedChangeBytesFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeBytesFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeBytesFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeBytesFileState.targetId == 55
            assert self.failedChangeBytesFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeBytesFileState.lock()
        assert self.failedChangeBytesFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeBytesFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeBytesFileState.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeBytesFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeBytesFileState.update({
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
        assert self.failedChangeBytesFileState.targetFilePath == "data/updated.bin"
        assert self.failedChangeBytesFileState.targetFileName == "updated.bin"
        assert self.failedChangeBytesFileState.targetFileSize == 88
        assert self.failedChangeBytesFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeBytesFileState.targetId == 43
        assert self.failedChangeBytesFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeBytesFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="failed change bytes file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change bytes file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change bytes file state error_identity",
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
                FailedChangeBytesFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeBytesFileState.__init_from_json__(instance.to_json()),
                FailedChangeBytesFileState.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeBytesFileState, FileEvent)
        assert isinstance(self.failedChangeBytesFileState, FileError)
        assert isinstance(self.failedChangeBytesFileState, FileStateError)
        assert isinstance(self.failedChangeBytesFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeBytesFileState, BytesFileEvent)
        assert isinstance(self.failedChangeBytesFileState, BytesFileError)
        assert isinstance(self.failedChangeBytesFileState, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeBytesFileState.set_target_from_file, self.failedChangeBytesFileState.set_target_from_instance):
            self.failedChangeBytesFileState.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeBytesFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeBytesFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeBytesFileState.targetBytesIsAnalyzed == True
            assert self.failedChangeBytesFileState.targetBytesFormat == "png"
            assert self.failedChangeBytesFileState.targetBytesIsBinary == True

            checksum = self.failedChangeBytesFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeBytesFileState.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedChangeBytesFileState()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeBytesFileState(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedChangeBytesFileState, attrName, newValue)
            assert getattr(self.failedChangeBytesFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeBytesFileState, attrName, badValue)

            assert getattr(self.failedChangeBytesFileState, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeBytesFileState, attrName)
            assert getattr(self.failedChangeBytesFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeBytesFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeBytesFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeBytesFileState.check_attributes_conformity() == False
            assert self.failedChangeBytesFileState.to_dict() == {}
            assert str(self.failedChangeBytesFileState) == "class not conform"

            setattr(self.failedChangeBytesFileState, f"_{attrName}", goodValue)
            assert self.failedChangeBytesFileState.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedChangeBytesFileState.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedChangeBytesFileState.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedChangeBytesFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeBytesFileState
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedChangeBytesFileState.to_dict()
        checksum = self.failedChangeBytesFileState.checksum

        assert self.failedChangeBytesFileState.update("not_a_dict") == False
        assert self.failedChangeBytesFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeBytesFileState.from_dict("not_a_dict") == False
        assert self.failedChangeBytesFileState.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedChangeBytesFileState.checksum == checksum

        with mock.patch.object(FailedChangeFileState, "to_dict", return_value=False):
            assert self.failedChangeBytesFileState.to_dict() == {}
        with mock.patch.object(FailedChangeFileState, "from_dict", return_value=False):
            assert self.failedChangeBytesFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeBytesFileState.check_attributes_conformity() == False

        self.failedChangeBytesFileState.lock()
        assert self.failedChangeBytesFileState.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedChangeBytesFileState.from_dict(data) == False
