"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerialized import *

class Test_fileSerialized_u(unittest.TestCase):
    """
        testing class of the FileSerialized

            attribute:
                fileSerialized: class to test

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
        self.fileSerialized = FileSerialized(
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
            eventType="fileSerialized",
            event="file serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileSerialized, FileSerialized)
        assert isinstance(self.fileSerialized, FileSerializationEvent)
        assert isinstance(self.fileSerialized, ClassSerializationEvent)
        assert isinstance(self.fileSerialized, FileEvent)
        assert isinstance(self.fileSerialized, ClassEvent)
        assert isinstance(self.fileSerialized, Event)
        assert isinstance(self.fileSerialized, MainClass)
        assert isinstance(self.fileSerialized, Exception)

        assert self.fileSerialized.id == 1
        assert self.fileSerialized.serializationFormat == "json"
        assert self.fileSerialized.targetFilePath == "data/report.txt"
        assert self.fileSerialized.targetFileName == "report.txt"
        assert self.fileSerialized.targetFileSize == 100
        assert self.fileSerialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileSerialized.targetId == 42
        assert self.fileSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.fileSerialized.targetClassName == "TestTargetFile"
        assert self.fileSerialized.targetClassId == 10
        assert self.fileSerialized.targetClassCode == 0x100
        assert self.fileSerialized.eventType == "fileSerialized"
        assert self.fileSerialized.event == "file serialized"
        assert self.fileSerialized.classType == "FileSerialized"
        assert self.fileSerialized.className == "FileSerialized"
        assert self.fileSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileSerialized = FileSerialized(readOnly=False)
        assert defaultFileSerialized.id == 0
        assert defaultFileSerialized.serializationFormat == "json"
        assert defaultFileSerialized.targetId == 0
        assert defaultFileSerialized.targetClassUuid == ""
        assert defaultFileSerialized.eventType == "fileSerializationEvent"
        assert defaultFileSerialized.event == "file serialized"
        assert defaultFileSerialized.classType == "FileSerialized"
        assert defaultFileSerialized.className == "FileSerialized"
        assert defaultFileSerialized.isConform == True

        with self.assertRaises(FileSerialized):
            raise defaultFileSerialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(FileEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassEvent):
            raise defaultFileSerialized
        with self.assertRaises(Event):
            raise defaultFileSerialized

        with self.assertRaises(TypeError):
            FileSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            FileSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileSerialized.to_dict()
        createdEvent = FileSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "fileSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileSerialized.to_json()
        createdEvent = FileSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.fileSerialized.id
        assert createdEvent.serializationFormat == self.fileSerialized.serializationFormat
        assert createdEvent.targetId == self.fileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileSerialized.to_bytes()
        createdEvent = FileSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.fileSerialized.id
        assert createdEvent.serializationFormat == self.fileSerialized.serializationFormat
        assert createdEvent.targetId == self.fileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileSerialized.set_target_from_file, self.fileSerialized.set_target_from_instance):
            self.fileSerialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileSerialized.targetId == 55
            assert self.fileSerialized.targetClassUuid == sourceFile.uuid
            assert self.fileSerialized.targetClassName == "CustomFile"
            assert self.fileSerialized.targetClassId == 12
            assert self.fileSerialized.targetClassCode == 0x120
            assert self.fileSerialized.targetFilePath == sourceFile.filePath
            assert self.fileSerialized.targetFileName == sourceFile.fileName
            assert self.fileSerialized.targetFileSize == sourceFile.fileSize
            assert self.fileSerialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileSerialized.targetId == 55
            assert self.fileSerialized.targetFileSize == sourceFile.fileSize

        self.fileSerialized.lock()
        assert self.fileSerialized.set_target_from_file(sourceFile) == False
        assert self.fileSerialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileSerialized.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileSerialized.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileSerialized.targetFilePath == "data/updated.txt"
        assert self.fileSerialized.targetFileName == "updated.txt"
        assert self.fileSerialized.targetFileSize == 88
        assert self.fileSerialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileSerialized.targetId == 43
        assert self.fileSerialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileSerialized(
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
            event="file serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerialized_identity",
            description="instance of file serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file serialized event_identity",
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
                FileSerialized.__init_from_dict__(instance.to_dict()),
                FileSerialized.__init_from_json__(instance.to_json()),
                FileSerialized.__init_from_bytes__(instance.to_bytes())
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
