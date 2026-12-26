"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileDeserialized import *

class Test_fileDeserialized_u(unittest.TestCase):
    """
        testing class of the FileDeserialized

            attribute:
                fileDeserialized: class to test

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
        self.fileDeserialized = FileDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="fileDeserialized",
            event="file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileDeserialized",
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
        assert isinstance(self.fileDeserialized, FileDeserialized)
        assert isinstance(self.fileDeserialized, FileSerializationEvent)
        assert isinstance(self.fileDeserialized, ClassSerializationEvent)
        assert isinstance(self.fileDeserialized, FileEvent)
        assert isinstance(self.fileDeserialized, ClassEvent)
        assert isinstance(self.fileDeserialized, Event)
        assert isinstance(self.fileDeserialized, MainClass)
        assert isinstance(self.fileDeserialized, Exception)

        assert self.fileDeserialized.id == 1
        assert self.fileDeserialized.serializationFormat == "json"
        assert self.fileDeserialized.targetFilePath == "data/report.txt"
        assert self.fileDeserialized.targetFileName == "report.txt"
        assert self.fileDeserialized.targetFileSize == 100
        assert self.fileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileDeserialized.targetId == 42
        assert self.fileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.fileDeserialized.targetClassName == "TestTargetFile"
        assert self.fileDeserialized.targetClassId == 10
        assert self.fileDeserialized.targetClassCode == 0x100
        assert self.fileDeserialized.eventType == "fileDeserialized"
        assert self.fileDeserialized.event == "file deserialized"
        assert self.fileDeserialized.classType == "FileDeserialized"
        assert self.fileDeserialized.className == "FileDeserialized"
        assert self.fileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = FileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "fileSerializationEvent"
        assert defaultFileDeserialized.event == "file deserialized"
        assert defaultFileDeserialized.classType == "FileDeserialized"
        assert defaultFileDeserialized.className == "FileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(FileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(FileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            FileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            FileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileDeserialized.to_dict()
        createdEvent = FileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "fileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileDeserialized.to_json()
        createdEvent = FileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.fileDeserialized.id
        assert createdEvent.serializationFormat == self.fileDeserialized.serializationFormat
        assert createdEvent.targetId == self.fileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileDeserialized.to_bytes()
        createdEvent = FileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.fileDeserialized.id
        assert createdEvent.serializationFormat == self.fileDeserialized.serializationFormat
        assert createdEvent.targetId == self.fileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileDeserialized.set_target_from_file, self.fileDeserialized.set_target_from_instance):
            self.fileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileDeserialized.targetId == 55
            assert self.fileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.fileDeserialized.targetClassName == "CustomFile"
            assert self.fileDeserialized.targetClassId == 12
            assert self.fileDeserialized.targetClassCode == 0x120
            assert self.fileDeserialized.targetFilePath == sourceFile.filePath
            assert self.fileDeserialized.targetFileName == sourceFile.fileName
            assert self.fileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.fileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileDeserialized.targetId == 55
            assert self.fileDeserialized.targetFileSize == sourceFile.fileSize

        self.fileDeserialized.lock()
        assert self.fileDeserialized.set_target_from_file(sourceFile) == False
        assert self.fileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileDeserialized.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileDeserialized.targetFilePath == "data/updated.txt"
        assert self.fileDeserialized.targetFileName == "updated.txt"
        assert self.fileDeserialized.targetFileSize == 88
        assert self.fileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileDeserialized.targetId == 43
        assert self.fileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileDeserialized(
            serializationFormat="json_identity",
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
            event="file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file deserialized event_identity",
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
                FileDeserialized.__init_from_dict__(instance.to_dict()),
                FileDeserialized.__init_from_json__(instance.to_json()),
                FileDeserialized.__init_from_bytes__(instance.to_bytes())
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
