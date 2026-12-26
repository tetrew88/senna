"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFilePriorityError import *

class Test_bytesFilePriorityError_u(unittest.TestCase):
    """
        testing class of the BytesFilePriorityError

            attribute:
                bytesFilePriorityError: class to test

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
        self.bytesFilePriorityError = BytesFilePriorityError(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="bytes file priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFilePriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFilePriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFilePriorityError, BytesFilePriorityError)
        assert isinstance(self.bytesFilePriorityError, FileStateError)
        assert isinstance(self.bytesFilePriorityError, ClassStateError)
        assert isinstance(self.bytesFilePriorityError, ClassStateEvent)
        assert isinstance(self.bytesFilePriorityError, ClassError)
        assert isinstance(self.bytesFilePriorityError, BytesFileError)
        assert isinstance(self.bytesFilePriorityError, BytesFileEvent)
        assert isinstance(self.bytesFilePriorityError, ClassEvent)
        assert isinstance(self.bytesFilePriorityError, Error)
        assert isinstance(self.bytesFilePriorityError, Event)
        assert isinstance(self.bytesFilePriorityError, MainClass)
        assert isinstance(self.bytesFilePriorityError, Exception)

        assert self.bytesFilePriorityError.id == 1
        assert self.bytesFilePriorityError.stateName == "priority"
        assert self.bytesFilePriorityError.oldState == "1"
        assert self.bytesFilePriorityError.newState == "3"
        assert self.bytesFilePriorityError.targetId == 42
        assert self.bytesFilePriorityError.eventType == "bytesFileStateError"
        assert self.bytesFilePriorityError.event == "bytes file priority error"
        assert self.bytesFilePriorityError.eventCode == 403
        assert self.bytesFilePriorityError.classType == "BytesFilePriorityError"
        assert self.bytesFilePriorityError.className == "BytesFilePriorityError"
        assert self.bytesFilePriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFilePriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStateError"
        assert defaultErr.event == "bytes file priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesFilePriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFilePriorityError):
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
            BytesFilePriorityError(stateName=123)
        with self.assertRaises(TypeError):
            BytesFilePriorityError(oldState=123)
        with self.assertRaises(TypeError):
            BytesFilePriorityError(newState=123)
        with self.assertRaises(TypeError):
            BytesFilePriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFilePriorityError.to_dict()
        createdError = BytesFilePriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFilePriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFilePriorityError.to_json()
        createdError = BytesFilePriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFilePriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFilePriorityError.to_bytes()
        createdError = BytesFilePriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "bytesFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFilePriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFilePriorityError.set_target_from_file, self.bytesFilePriorityError.set_target_from_instance):
            self.bytesFilePriorityError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFilePriorityError.targetId == 55
            assert self.bytesFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.bytesFilePriorityError.targetClassName == "CustomFile"
            assert self.bytesFilePriorityError.targetClassId == 12
            assert self.bytesFilePriorityError.targetClassCode == 0x120
            assert self.bytesFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.bytesFilePriorityError.targetFileName == sourceFile.fileName
            assert self.bytesFilePriorityError.targetFileSize == sourceFile.fileSize
            assert self.bytesFilePriorityError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFilePriorityError.targetId == 55
            assert self.bytesFilePriorityError.targetFileSize == sourceFile.fileSize

        self.bytesFilePriorityError.lock()
        assert self.bytesFilePriorityError.set_target_from_file(sourceFile) == False
        assert self.bytesFilePriorityError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFilePriorityError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFilePriorityError.update({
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
        assert self.bytesFilePriorityError.targetFilePath == "data/updated.bin"
        assert self.bytesFilePriorityError.targetFileName == "updated.bin"
        assert self.bytesFilePriorityError.targetFileSize == 88
        assert self.bytesFilePriorityError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFilePriorityError.targetId == 43
        assert self.bytesFilePriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFilePriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="bytes file priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FilePriorityError_identity",
            description="instance of bytes file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file priority error_identity",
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
                BytesFilePriorityError.__init_from_dict__(instance.to_dict()),
                BytesFilePriorityError.__init_from_json__(instance.to_json()),
                BytesFilePriorityError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFilePriorityError, FileEvent)
        assert isinstance(self.bytesFilePriorityError, FileError)
        assert isinstance(self.bytesFilePriorityError, FileStateError)
        assert isinstance(self.bytesFilePriorityError, FilePriorityError)
        assert isinstance(self.bytesFilePriorityError, BytesFileEvent)
        assert isinstance(self.bytesFilePriorityError, BytesFileError)
        assert isinstance(self.bytesFilePriorityError, BytesFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFilePriorityError.set_target_from_file, self.bytesFilePriorityError.set_target_from_instance):
            self.bytesFilePriorityError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.bytesFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.bytesFilePriorityError.targetBytesIsAnalyzed == True
            assert self.bytesFilePriorityError.targetBytesFormat == "png"
            assert self.bytesFilePriorityError.targetBytesIsBinary == True

            checksum = self.bytesFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFilePriorityError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFilePriorityError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFilePriorityError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFilePriorityError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFilePriorityError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFilePriorityError, attrName, newValue)
            assert getattr(self.bytesFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFilePriorityError, attrName, badValue)

            assert getattr(self.bytesFilePriorityError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFilePriorityError, attrName)
            assert getattr(self.bytesFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.bytesFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.bytesFilePriorityError.check_attributes_conformity() == False
            assert self.bytesFilePriorityError.to_dict() == {}
            assert str(self.bytesFilePriorityError) == "class not conform"

            setattr(self.bytesFilePriorityError, f"_{attrName}", goodValue)
            assert self.bytesFilePriorityError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFilePriorityError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFilePriorityError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFilePriorityError
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFilePriorityError.to_dict()
        checksum = self.bytesFilePriorityError.checksum

        assert self.bytesFilePriorityError.update("not_a_dict") == False
        assert self.bytesFilePriorityError.update({"unknownKey": 1}) == False
        assert self.bytesFilePriorityError.from_dict("not_a_dict") == False
        assert self.bytesFilePriorityError.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFilePriorityError.checksum == checksum

        with mock.patch.object(FilePriorityError, "to_dict", return_value=False):
            assert self.bytesFilePriorityError.to_dict() == {}
        with mock.patch.object(FilePriorityError, "from_dict", return_value=False):
            assert self.bytesFilePriorityError.from_dict(data) == False
        with mock.patch.object(FilePriorityError, "check_attributes_conformity", return_value=False):
            assert self.bytesFilePriorityError.check_attributes_conformity() == False

        self.bytesFilePriorityError.lock()
        assert self.bytesFilePriorityError.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFilePriorityError.from_dict(data) == False
