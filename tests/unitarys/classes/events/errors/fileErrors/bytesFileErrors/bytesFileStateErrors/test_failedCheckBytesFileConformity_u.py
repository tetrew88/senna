"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedCheckBytesFileConformity import *

class Test_failedCheckBytesFileConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileConformity

            attribute:
                failedCheckBytesFileConformity: class to test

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
        self.failedCheckBytesFileConformity = FailedCheckBytesFileConformity(
            id=1,
            stateName="isConform",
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
            event="failed check bytes file conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesFileConformity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesFileConformity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileConformityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesFileConformity, FailedCheckBytesFileConformity)
        assert isinstance(self.failedCheckBytesFileConformity, FileStateError)
        assert isinstance(self.failedCheckBytesFileConformity, ClassStateError)
        assert isinstance(self.failedCheckBytesFileConformity, ClassStateEvent)
        assert isinstance(self.failedCheckBytesFileConformity, ClassError)
        assert isinstance(self.failedCheckBytesFileConformity, BytesFileError)
        assert isinstance(self.failedCheckBytesFileConformity, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileConformity, ClassEvent)
        assert isinstance(self.failedCheckBytesFileConformity, Error)
        assert isinstance(self.failedCheckBytesFileConformity, Event)
        assert isinstance(self.failedCheckBytesFileConformity, MainClass)
        assert isinstance(self.failedCheckBytesFileConformity, Exception)

        assert self.failedCheckBytesFileConformity.id == 1
        assert self.failedCheckBytesFileConformity.stateName == "isConform"
        assert self.failedCheckBytesFileConformity.oldState == "False"
        assert self.failedCheckBytesFileConformity.newState == "True"
        assert self.failedCheckBytesFileConformity.targetId == 42
        assert self.failedCheckBytesFileConformity.eventType == "bytesFileStateError"
        assert self.failedCheckBytesFileConformity.event == "failed check bytes file conformity"
        assert self.failedCheckBytesFileConformity.eventCode == 500
        assert self.failedCheckBytesFileConformity.classType == "FailedCheckBytesFileConformity"
        assert self.failedCheckBytesFileConformity.className == "FailedCheckBytesFileConformity"
        assert self.failedCheckBytesFileConformity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesFileConformity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isConform"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "failed check bytes file conformity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesFileConformity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesFileConformity):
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
            FailedCheckBytesFileConformity(stateName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(oldState=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(newState=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesFileConformity.to_dict()
        createdError = FailedCheckBytesFileConformity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesFileConformity)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isConform"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileConformity.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesFileConformity.to_json()
        createdError = FailedCheckBytesFileConformity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileConformity.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesFileConformity.to_bytes()
        createdError = FailedCheckBytesFileConformity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesFileConformity)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesFileConformity.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesFileConformity.set_target_from_file, self.failedCheckBytesFileConformity.set_target_from_instance):
            self.failedCheckBytesFileConformity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileConformity.targetId == 55
            assert self.failedCheckBytesFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileConformity.targetClassName == "CustomFile"
            assert self.failedCheckBytesFileConformity.targetClassId == 12
            assert self.failedCheckBytesFileConformity.targetClassCode == 0x120
            assert self.failedCheckBytesFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileConformity.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesFileConformity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesFileConformity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesFileConformity.targetId == 55
            assert self.failedCheckBytesFileConformity.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesFileConformity.lock()
        assert self.failedCheckBytesFileConformity.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesFileConformity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesFileConformity.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesFileConformity.update({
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
        assert self.failedCheckBytesFileConformity.targetFilePath == "data/updated.bin"
        assert self.failedCheckBytesFileConformity.targetFileName == "updated.bin"
        assert self.failedCheckBytesFileConformity.targetFileSize == 88
        assert self.failedCheckBytesFileConformity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesFileConformity.targetId == 43
        assert self.failedCheckBytesFileConformity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesFileConformity(
            stateName="isConform_identity",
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
            event="failed check bytes file conformity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileConformity_identity",
            description="instance of failed check bytes file conformity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileConformity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes file conformity error_identity",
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
                FailedCheckBytesFileConformity.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesFileConformity.__init_from_json__(instance.to_json()),
                FailedCheckBytesFileConformity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesFileConformity, FileEvent)
        assert isinstance(self.failedCheckBytesFileConformity, FileError)
        assert isinstance(self.failedCheckBytesFileConformity, FileStateError)
        assert isinstance(self.failedCheckBytesFileConformity, FailedCheckFileConformity)
        assert isinstance(self.failedCheckBytesFileConformity, BytesFileEvent)
        assert isinstance(self.failedCheckBytesFileConformity, BytesFileError)
        assert isinstance(self.failedCheckBytesFileConformity, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckBytesFileConformity.set_target_from_file, self.failedCheckBytesFileConformity.set_target_from_instance):
            self.failedCheckBytesFileConformity.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesFileConformity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesFileConformity.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesFileConformity.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesFileConformity.targetBytesFormat == "png"
            assert self.failedCheckBytesFileConformity.targetBytesIsBinary == True

            checksum = self.failedCheckBytesFileConformity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesFileConformity.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesFileConformity()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesFileConformity(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesFileConformity, attrName, newValue)
            assert getattr(self.failedCheckBytesFileConformity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesFileConformity, attrName, badValue)

            assert getattr(self.failedCheckBytesFileConformity, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesFileConformity, attrName)
            assert getattr(self.failedCheckBytesFileConformity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesFileConformity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesFileConformity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesFileConformity.check_attributes_conformity() == False
            assert self.failedCheckBytesFileConformity.to_dict() == {}
            assert str(self.failedCheckBytesFileConformity) == "class not conform"

            setattr(self.failedCheckBytesFileConformity, f"_{attrName}", goodValue)
            assert self.failedCheckBytesFileConformity.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesFileConformity.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesFileConformity.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesFileConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesFileConformity
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedCheckBytesFileConformity.to_dict()
        checksum = self.failedCheckBytesFileConformity.checksum

        assert self.failedCheckBytesFileConformity.update("not_a_dict") == False
        assert self.failedCheckBytesFileConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesFileConformity.from_dict("not_a_dict") == False
        assert self.failedCheckBytesFileConformity.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileConformity.checksum == checksum

        with mock.patch.object(FailedCheckFileConformity, "to_dict", return_value=False):
            assert self.failedCheckBytesFileConformity.to_dict() == {}
        with mock.patch.object(FailedCheckFileConformity, "from_dict", return_value=False):
            assert self.failedCheckBytesFileConformity.from_dict(data) == False
        with mock.patch.object(FailedCheckFileConformity, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesFileConformity.check_attributes_conformity() == False

        self.failedCheckBytesFileConformity.lock()
        assert self.failedCheckBytesFileConformity.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedCheckBytesFileConformity.from_dict(data) == False
