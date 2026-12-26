"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileExtraDataUpdated import *

class Test_bytesFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFileExtraDataUpdated

            attribute:
                bytesFileExtraDataUpdated: class to test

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
        self.bytesFileExtraDataUpdated = BytesFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="bytesFileMetadataEvent",
            event="bytes file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileExtraDataUpdated, BytesFileExtraDataUpdated)
        assert isinstance(self.bytesFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, Event)
        assert isinstance(self.bytesFileExtraDataUpdated, MainClass)
        assert isinstance(self.bytesFileExtraDataUpdated, Exception)

        assert self.bytesFileExtraDataUpdated.id == 1
        assert self.bytesFileExtraDataUpdated.metadataField == "extraData"
        assert self.bytesFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.bytesFileExtraDataUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFileExtraDataUpdated.targetFileName == "report.bin"
        assert self.bytesFileExtraDataUpdated.targetFileSize == 100
        assert self.bytesFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileExtraDataUpdated.targetId == 42
        assert self.bytesFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.bytesFileExtraDataUpdated.targetClassId == 10
        assert self.bytesFileExtraDataUpdated.targetClassCode == 0x100
        assert self.bytesFileExtraDataUpdated.eventType == "bytesFileMetadataEvent"
        assert self.bytesFileExtraDataUpdated.event == "bytes file extra data updated"
        assert self.bytesFileExtraDataUpdated.classType == "BytesFileExtraDataUpdated"
        assert self.bytesFileExtraDataUpdated.className == "BytesFileExtraDataUpdated"
        assert self.bytesFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesFileMetadataEvent"
        assert defaultEvt.event == "bytes file extra data updated"
        assert defaultEvt.classType == "BytesFileExtraDataUpdated"
        assert defaultEvt.className == "BytesFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileExtraDataUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileExtraDataUpdated.to_dict()
        createdEvent = BytesFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileExtraDataUpdated.to_json()
        createdEvent = BytesFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.bytesFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileExtraDataUpdated.to_bytes()
        createdEvent = BytesFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.bytesFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileExtraDataUpdated.set_target_from_file, self.bytesFileExtraDataUpdated.set_target_from_instance):
            self.bytesFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileExtraDataUpdated.targetId == 55
            assert self.bytesFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.bytesFileExtraDataUpdated.targetClassId == 12
            assert self.bytesFileExtraDataUpdated.targetClassCode == 0x120
            assert self.bytesFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileExtraDataUpdated.targetId == 55
            assert self.bytesFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFileExtraDataUpdated.lock()
        assert self.bytesFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileExtraDataUpdated.update({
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
        assert self.bytesFileExtraDataUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFileExtraDataUpdated.targetFileName == "updated.bin"
        assert self.bytesFileExtraDataUpdated.targetFileSize == 88
        assert self.bytesFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileExtraDataUpdated.targetId == 43
        assert self.bytesFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            eventType="fileMetadataEvent_identity",
            event="bytes file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of bytes file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file extra data updated event_identity",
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
                BytesFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                BytesFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                BytesFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFileExtraDataUpdated, FileEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.bytesFileExtraDataUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileExtraDataUpdated, BytesFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileExtraDataUpdated.set_target_from_file, self.bytesFileExtraDataUpdated.set_target_from_instance):
            self.bytesFileExtraDataUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileExtraDataUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFileExtraDataUpdated.targetBytesFormat == "png"
            assert self.bytesFileExtraDataUpdated.targetBytesIsBinary == True

            checksum = self.bytesFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileExtraDataUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileExtraDataUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileExtraDataUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.bytesFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.bytesFileExtraDataUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileExtraDataUpdated, attrName)
            assert getattr(self.bytesFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.bytesFileExtraDataUpdated.to_dict() == {}
            assert str(self.bytesFileExtraDataUpdated) == "class not conform"

            setattr(self.bytesFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.bytesFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileExtraDataUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileExtraDataUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileExtraDataUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileExtraDataUpdated.to_dict()
        checksum = self.bytesFileExtraDataUpdated.checksum

        assert self.bytesFileExtraDataUpdated.update("not_a_dict") == False
        assert self.bytesFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.bytesFileExtraDataUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(FileExtraDataUpdated, "to_dict", return_value=False):
            assert self.bytesFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(FileExtraDataUpdated, "from_dict", return_value=False):
            assert self.bytesFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(FileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileExtraDataUpdated.check_attributes_conformity() == False

        self.bytesFileExtraDataUpdated.lock()
        assert self.bytesFileExtraDataUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileExtraDataUpdated.from_dict(data) == False
