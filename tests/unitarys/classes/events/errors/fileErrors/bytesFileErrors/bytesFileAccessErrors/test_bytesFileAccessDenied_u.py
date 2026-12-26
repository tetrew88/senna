"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessDenied import *

class Test_bytesFileAccessDenied_u(unittest.TestCase):
    """
        testing class of the BytesFileAccessDenied

            attribute:
                bytesFileAccessDenied: class to test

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
        self.bytesFileAccessDenied = BytesFileAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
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
            eventType="bytesFileAccessError",
            event="bytes file access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="BytesFileAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileAccessDenied, BytesFileAccessDenied)
        assert isinstance(self.bytesFileAccessDenied, FileAccessError)
        assert isinstance(self.bytesFileAccessDenied, ClassAccessError)
        assert isinstance(self.bytesFileAccessDenied, ClassAccessEvent)
        assert isinstance(self.bytesFileAccessDenied, ClassError)
        assert isinstance(self.bytesFileAccessDenied, BytesFileError)
        assert isinstance(self.bytesFileAccessDenied, BytesFileEvent)
        assert isinstance(self.bytesFileAccessDenied, ClassEvent)
        assert isinstance(self.bytesFileAccessDenied, Error)
        assert isinstance(self.bytesFileAccessDenied, Event)
        assert isinstance(self.bytesFileAccessDenied, MainClass)
        assert isinstance(self.bytesFileAccessDenied, Exception)

        assert self.bytesFileAccessDenied.id == 1
        assert self.bytesFileAccessDenied.accessorName == "unauthorizedActor"
        assert self.bytesFileAccessDenied.accessType == "read"
        assert self.bytesFileAccessDenied.targetId == 42
        assert self.bytesFileAccessDenied.eventType == "bytesFileAccessError"
        assert self.bytesFileAccessDenied.event == "bytes file access denied"
        assert self.bytesFileAccessDenied.eventCode == 403
        assert self.bytesFileAccessDenied.eventLevel == 3
        assert self.bytesFileAccessDenied.classType == "BytesFileAccessDenied"
        assert self.bytesFileAccessDenied.className == "BytesFileAccessDenied"
        assert self.bytesFileAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileAccessError"
        assert defaultErr.event == "bytes file access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "BytesFileAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileAccessDenied):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            BytesFileAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            BytesFileAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            BytesFileAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileAccessDenied.to_dict()
        createdError = BytesFileAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "bytesFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileAccessDenied.to_json()
        createdError = BytesFileAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "bytesFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileAccessDenied.to_bytes()
        createdError = BytesFileAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "bytesFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileAccessDenied.set_target_from_file, self.bytesFileAccessDenied.set_target_from_instance):
            self.bytesFileAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAccessDenied.targetId == 55
            assert self.bytesFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAccessDenied.targetClassName == "CustomFile"
            assert self.bytesFileAccessDenied.targetClassId == 12
            assert self.bytesFileAccessDenied.targetClassCode == 0x120
            assert self.bytesFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.bytesFileAccessDenied.targetFileName == sourceFile.fileName
            assert self.bytesFileAccessDenied.targetFileSize == sourceFile.fileSize
            assert self.bytesFileAccessDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileAccessDenied.targetId == 55
            assert self.bytesFileAccessDenied.targetFileSize == sourceFile.fileSize

        self.bytesFileAccessDenied.lock()
        assert self.bytesFileAccessDenied.set_target_from_file(sourceFile) == False
        assert self.bytesFileAccessDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileAccessDenied.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileAccessDenied.update({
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
        assert self.bytesFileAccessDenied.targetFilePath == "data/updated.bin"
        assert self.bytesFileAccessDenied.targetFileName == "updated.bin"
        assert self.bytesFileAccessDenied.targetFileSize == 88
        assert self.bytesFileAccessDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileAccessDenied.targetId == 43
        assert self.bytesFileAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessError_identity",
            event="bytes file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of bytes file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file access denied error_identity",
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
                BytesFileAccessDenied.__init_from_dict__(instance.to_dict()),
                BytesFileAccessDenied.__init_from_json__(instance.to_json()),
                BytesFileAccessDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileAccessDenied, FileEvent)
        assert isinstance(self.bytesFileAccessDenied, FileError)
        assert isinstance(self.bytesFileAccessDenied, FileAccessError)
        assert isinstance(self.bytesFileAccessDenied, FileAccessDenied)
        assert isinstance(self.bytesFileAccessDenied, BytesFileEvent)
        assert isinstance(self.bytesFileAccessDenied, BytesFileError)
        assert isinstance(self.bytesFileAccessDenied, BytesFileAccessError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileAccessDenied.set_target_from_file, self.bytesFileAccessDenied.set_target_from_instance):
            self.bytesFileAccessDenied.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.bytesFileAccessDenied.targetBytesIsAnalyzed == True
            assert self.bytesFileAccessDenied.targetBytesFormat == "png"
            assert self.bytesFileAccessDenied.targetBytesIsBinary == True

            checksum = self.bytesFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileAccessDenied.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileAccessDenied()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileAccessDenied(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileAccessDenied(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileAccessDenied(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileAccessDenied, attrName, newValue)
            assert getattr(self.bytesFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileAccessDenied, attrName, badValue)

            assert getattr(self.bytesFileAccessDenied, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileAccessDenied, attrName)
            assert getattr(self.bytesFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.bytesFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.bytesFileAccessDenied.check_attributes_conformity() == False
            assert self.bytesFileAccessDenied.to_dict() == {}
            assert str(self.bytesFileAccessDenied) == "class not conform"

            setattr(self.bytesFileAccessDenied, f"_{attrName}", goodValue)
            assert self.bytesFileAccessDenied.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileAccessDenied.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileAccessDenied.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileAccessDenied
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileAccessDenied.to_dict()
        checksum = self.bytesFileAccessDenied.checksum

        assert self.bytesFileAccessDenied.update("not_a_dict") == False
        assert self.bytesFileAccessDenied.update({"unknownKey": 1}) == False
        assert self.bytesFileAccessDenied.from_dict("not_a_dict") == False
        assert self.bytesFileAccessDenied.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAccessDenied.checksum == checksum

        with mock.patch.object(FileAccessDenied, "to_dict", return_value=False):
            assert self.bytesFileAccessDenied.to_dict() == {}
        with mock.patch.object(FileAccessDenied, "from_dict", return_value=False):
            assert self.bytesFileAccessDenied.from_dict(data) == False
        with mock.patch.object(FileAccessDenied, "check_attributes_conformity", return_value=False):
            assert self.bytesFileAccessDenied.check_attributes_conformity() == False

        self.bytesFileAccessDenied.lock()
        assert self.bytesFileAccessDenied.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAccessDenied.from_dict(data) == False
