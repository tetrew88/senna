"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumComputed import *

class Test_bytesFileChecksumComputed_u(unittest.TestCase):
    """
        testing class of the BytesFileChecksumComputed

            attribute:
                bytesFileChecksumComputed: class to test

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
        self.bytesFileChecksumComputed = BytesFileChecksumComputed(
            id=1,
            accessorName="debug_console",
            accessType="checksum",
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
            eventType="bytesFileAccessEvent",
            event="bytes file checksum computed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileChecksumComputed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileChecksumComputed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumComputedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileChecksumComputed, BytesFileChecksumComputed)
        assert isinstance(self.bytesFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.bytesFileChecksumComputed, ClassAccessEvent)
        assert isinstance(self.bytesFileChecksumComputed, BytesFileEvent)
        assert isinstance(self.bytesFileChecksumComputed, ClassEvent)
        assert isinstance(self.bytesFileChecksumComputed, Event)
        assert isinstance(self.bytesFileChecksumComputed, MainClass)
        assert isinstance(self.bytesFileChecksumComputed, Exception)

        assert self.bytesFileChecksumComputed.id == 1
        assert self.bytesFileChecksumComputed.accessorName == "debug_console"
        assert self.bytesFileChecksumComputed.accessType == "checksum"
        assert self.bytesFileChecksumComputed.targetFilePath == "data/report.bin"
        assert self.bytesFileChecksumComputed.targetFileName == "report.bin"
        assert self.bytesFileChecksumComputed.targetFileSize == 100
        assert self.bytesFileChecksumComputed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileChecksumComputed.targetId == 42
        assert self.bytesFileChecksumComputed.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileChecksumComputed.eventType == "bytesFileAccessEvent"
        assert self.bytesFileChecksumComputed.event == "bytes file checksum computed"
        assert self.bytesFileChecksumComputed.classType == "BytesFileChecksumComputed"
        assert self.bytesFileChecksumComputed.className == "BytesFileChecksumComputed"
        assert self.bytesFileChecksumComputed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileChecksumComputed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "checksum"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileAccessEvent"
        assert defaultEvt.event == "bytes file checksum computed"
        assert defaultEvt.classType == "BytesFileChecksumComputed"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileChecksumComputed):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(accessorName=123)
        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(accessType=123)
        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileChecksumComputed.to_dict()
        createdEvent = BytesFileChecksumComputed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumComputed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumComputed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileChecksumComputed.to_json()
        createdEvent = BytesFileChecksumComputed.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumComputed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumComputed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileChecksumComputed.to_bytes()
        createdEvent = BytesFileChecksumComputed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumComputed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumComputed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileChecksumComputed.set_target_from_file, self.bytesFileChecksumComputed.set_target_from_instance):
            self.bytesFileChecksumComputed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileChecksumComputed.targetId == 55
            assert self.bytesFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.bytesFileChecksumComputed.targetClassName == "CustomFile"
            assert self.bytesFileChecksumComputed.targetClassId == 12
            assert self.bytesFileChecksumComputed.targetClassCode == 0x120
            assert self.bytesFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.bytesFileChecksumComputed.targetFileName == sourceFile.fileName
            assert self.bytesFileChecksumComputed.targetFileSize == sourceFile.fileSize
            assert self.bytesFileChecksumComputed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileChecksumComputed.targetId == 55
            assert self.bytesFileChecksumComputed.targetFileSize == sourceFile.fileSize

        self.bytesFileChecksumComputed.lock()
        assert self.bytesFileChecksumComputed.set_target_from_file(sourceFile) == False
        assert self.bytesFileChecksumComputed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileChecksumComputed.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileChecksumComputed.update({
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
        assert self.bytesFileChecksumComputed.targetFilePath == "data/updated.bin"
        assert self.bytesFileChecksumComputed.targetFileName == "updated.bin"
        assert self.bytesFileChecksumComputed.targetFileSize == 88
        assert self.bytesFileChecksumComputed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileChecksumComputed.targetId == 43
        assert self.bytesFileChecksumComputed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileChecksumComputed(
            accessorName="_identity",
            accessType="checksum_identity",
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
            eventType="fileAccessEvent_identity",
            event="bytes file checksum computed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumComputed_identity",
            description="instance of bytes file checksum computed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumComputed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file checksum computed event_identity",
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
                BytesFileChecksumComputed.__init_from_dict__(instance.to_dict()),
                BytesFileChecksumComputed.__init_from_json__(instance.to_json()),
                BytesFileChecksumComputed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileChecksumComputed, FileEvent)
        assert isinstance(self.bytesFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.bytesFileChecksumComputed, FileChecksumComputed)
        assert isinstance(self.bytesFileChecksumComputed, BytesFileEvent)
        assert isinstance(self.bytesFileChecksumComputed, BytesFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileChecksumComputed.set_target_from_file, self.bytesFileChecksumComputed.set_target_from_instance):
            self.bytesFileChecksumComputed.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.bytesFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.bytesFileChecksumComputed.targetBytesIsAnalyzed == True
            assert self.bytesFileChecksumComputed.targetBytesFormat == "png"
            assert self.bytesFileChecksumComputed.targetBytesIsBinary == True

            checksum = self.bytesFileChecksumComputed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileChecksumComputed.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileChecksumComputed()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileChecksumComputed(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileChecksumComputed, attrName, newValue)
            assert getattr(self.bytesFileChecksumComputed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileChecksumComputed, attrName, badValue)

            assert getattr(self.bytesFileChecksumComputed, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileChecksumComputed, attrName)
            assert getattr(self.bytesFileChecksumComputed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileChecksumComputed, f"_{attrName}", badValue)
            assert getattr(self.bytesFileChecksumComputed, f"check_{attrName}_conformity")() == False
            assert self.bytesFileChecksumComputed.check_attributes_conformity() == False
            assert self.bytesFileChecksumComputed.to_dict() == {}
            assert str(self.bytesFileChecksumComputed) == "class not conform"

            setattr(self.bytesFileChecksumComputed, f"_{attrName}", goodValue)
            assert self.bytesFileChecksumComputed.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileChecksumComputed.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileChecksumComputed.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileChecksumComputed
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileChecksumComputed.to_dict()
        checksum = self.bytesFileChecksumComputed.checksum

        assert self.bytesFileChecksumComputed.update("not_a_dict") == False
        assert self.bytesFileChecksumComputed.update({"unknownKey": 1}) == False
        assert self.bytesFileChecksumComputed.from_dict("not_a_dict") == False
        assert self.bytesFileChecksumComputed.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileChecksumComputed.checksum == checksum

        with mock.patch.object(FileChecksumComputed, "to_dict", return_value=False):
            assert self.bytesFileChecksumComputed.to_dict() == {}
        with mock.patch.object(FileChecksumComputed, "from_dict", return_value=False):
            assert self.bytesFileChecksumComputed.from_dict(data) == False
        with mock.patch.object(FileChecksumComputed, "check_attributes_conformity", return_value=False):
            assert self.bytesFileChecksumComputed.check_attributes_conformity() == False

        self.bytesFileChecksumComputed.lock()
        assert self.bytesFileChecksumComputed.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileChecksumComputed.from_dict(data) == False
