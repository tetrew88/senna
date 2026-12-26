"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileDeserialized import *

class Test_bytesFileDeserialized_u(unittest.TestCase):
    """
        testing class of the BytesFileDeserialized

            attribute:
                bytesFileDeserialized: class to test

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
        self.bytesFileDeserialized = BytesFileDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="bytesFileDeserialized",
            event="bytes file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileDeserialized, BytesFileDeserialized)
        assert isinstance(self.bytesFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesFileDeserialized, ClassSerializationEvent)
        assert isinstance(self.bytesFileDeserialized, BytesFileEvent)
        assert isinstance(self.bytesFileDeserialized, ClassEvent)
        assert isinstance(self.bytesFileDeserialized, Event)
        assert isinstance(self.bytesFileDeserialized, MainClass)
        assert isinstance(self.bytesFileDeserialized, Exception)

        assert self.bytesFileDeserialized.id == 1
        assert self.bytesFileDeserialized.serializationFormat == "json"
        assert self.bytesFileDeserialized.targetFilePath == "data/report.bin"
        assert self.bytesFileDeserialized.targetFileName == "report.bin"
        assert self.bytesFileDeserialized.targetFileSize == 100
        assert self.bytesFileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileDeserialized.targetId == 42
        assert self.bytesFileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileDeserialized.targetClassName == "TestTargetFile"
        assert self.bytesFileDeserialized.targetClassId == 10
        assert self.bytesFileDeserialized.targetClassCode == 0x100
        assert self.bytesFileDeserialized.eventType == "bytesFileDeserialized"
        assert self.bytesFileDeserialized.event == "bytes file deserialized"
        assert self.bytesFileDeserialized.classType == "BytesFileDeserialized"
        assert self.bytesFileDeserialized.className == "BytesFileDeserialized"
        assert self.bytesFileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = BytesFileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "bytesFileSerializationEvent"
        assert defaultFileDeserialized.event == "bytes file deserialized"
        assert defaultFileDeserialized.classType == "BytesFileDeserialized"
        assert defaultFileDeserialized.className == "BytesFileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(BytesFileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(BytesFileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            BytesFileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileDeserialized.to_dict()
        createdEvent = BytesFileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesFileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileDeserialized.to_json()
        createdEvent = BytesFileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileDeserialized.to_bytes()
        createdEvent = BytesFileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileDeserialized.set_target_from_file, self.bytesFileDeserialized.set_target_from_instance):
            self.bytesFileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDeserialized.targetId == 55
            assert self.bytesFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDeserialized.targetClassName == "CustomFile"
            assert self.bytesFileDeserialized.targetClassId == 12
            assert self.bytesFileDeserialized.targetClassCode == 0x120
            assert self.bytesFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesFileDeserialized.targetFileName == sourceFile.fileName
            assert self.bytesFileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.bytesFileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileDeserialized.targetId == 55
            assert self.bytesFileDeserialized.targetFileSize == sourceFile.fileSize

        self.bytesFileDeserialized.lock()
        assert self.bytesFileDeserialized.set_target_from_file(sourceFile) == False
        assert self.bytesFileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileDeserialized.update({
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
        assert self.bytesFileDeserialized.targetFilePath == "data/updated.bin"
        assert self.bytesFileDeserialized.targetFileName == "updated.bin"
        assert self.bytesFileDeserialized.targetFileSize == 88
        assert self.bytesFileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileDeserialized.targetId == 43
        assert self.bytesFileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileDeserialized(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="bytes file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of bytes file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file deserialized event_identity",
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
                BytesFileDeserialized.__init_from_dict__(instance.to_dict()),
                BytesFileDeserialized.__init_from_json__(instance.to_json()),
                BytesFileDeserialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileDeserialized, FileEvent)
        assert isinstance(self.bytesFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesFileDeserialized, FileDeserialized)
        assert isinstance(self.bytesFileDeserialized, BytesFileEvent)
        assert isinstance(self.bytesFileDeserialized, BytesFileSerializationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileDeserialized.set_target_from_file, self.bytesFileDeserialized.set_target_from_instance):
            self.bytesFileDeserialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesFileDeserialized.targetBytesIsAnalyzed == True
            assert self.bytesFileDeserialized.targetBytesFormat == "png"
            assert self.bytesFileDeserialized.targetBytesIsBinary == True

            checksum = self.bytesFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileDeserialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileDeserialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileDeserialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileDeserialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDeserialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileDeserialized, attrName, newValue)
            assert getattr(self.bytesFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileDeserialized, attrName, badValue)

            assert getattr(self.bytesFileDeserialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileDeserialized, attrName)
            assert getattr(self.bytesFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.bytesFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.bytesFileDeserialized.check_attributes_conformity() == False
            assert self.bytesFileDeserialized.to_dict() == {}
            assert str(self.bytesFileDeserialized) == "class not conform"

            setattr(self.bytesFileDeserialized, f"_{attrName}", goodValue)
            assert self.bytesFileDeserialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileDeserialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileDeserialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileDeserialized
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileDeserialized.to_dict()
        checksum = self.bytesFileDeserialized.checksum

        assert self.bytesFileDeserialized.update("not_a_dict") == False
        assert self.bytesFileDeserialized.update({"unknownKey": 1}) == False
        assert self.bytesFileDeserialized.from_dict("not_a_dict") == False
        assert self.bytesFileDeserialized.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDeserialized.checksum == checksum

        with mock.patch.object(FileDeserialized, "to_dict", return_value=False):
            assert self.bytesFileDeserialized.to_dict() == {}
        with mock.patch.object(FileDeserialized, "from_dict", return_value=False):
            assert self.bytesFileDeserialized.from_dict(data) == False
        with mock.patch.object(FileDeserialized, "check_attributes_conformity", return_value=False):
            assert self.bytesFileDeserialized.check_attributes_conformity() == False

        self.bytesFileDeserialized.lock()
        assert self.bytesFileDeserialized.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDeserialized.from_dict(data) == False
