"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileRegistered import *

class Test_fileRegistered_u(unittest.TestCase):
    """
        testing class of the FileRegistered

            attribute:
                fileRegistered: class to test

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
        self.fileRegistered = FileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            eventType="fileStorageEvent",
            event="file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileRegistered, FileRegistered)
        assert isinstance(self.fileRegistered, FileStorageEvent)
        assert isinstance(self.fileRegistered, ClassStorageEvent)
        assert isinstance(self.fileRegistered, FileEvent)
        assert isinstance(self.fileRegistered, ClassEvent)
        assert isinstance(self.fileRegistered, Event)
        assert isinstance(self.fileRegistered, MainClass)
        assert isinstance(self.fileRegistered, Exception)

        assert self.fileRegistered.id == 1
        assert self.fileRegistered.storageName == "memory_registry"
        assert self.fileRegistered.storageAction == "register"
        assert self.fileRegistered.targetFilePath == "data/report.txt"
        assert self.fileRegistered.targetFileName == "report.txt"
        assert self.fileRegistered.targetFileSize == 100
        assert self.fileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileRegistered.targetId == 42
        assert self.fileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.fileRegistered.eventType == "fileStorageEvent"
        assert self.fileRegistered.event == "file registered"
        assert self.fileRegistered.classType == "FileRegistered"
        assert self.fileRegistered.className == "FileRegistered"
        assert self.fileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileStorageEvent"
        assert defaultEvt.event == "file registered"
        assert defaultEvt.classType == "FileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            FileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            FileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileRegistered.to_dict()
        createdEvent = FileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileRegistered.to_json()
        createdEvent = FileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileRegistered.to_bytes()
        createdEvent = FileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileRegistered.set_target_from_file, self.fileRegistered.set_target_from_instance):
            self.fileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileRegistered.targetId == 55
            assert self.fileRegistered.targetClassUuid == sourceFile.uuid
            assert self.fileRegistered.targetClassName == "CustomFile"
            assert self.fileRegistered.targetClassId == 12
            assert self.fileRegistered.targetClassCode == 0x120
            assert self.fileRegistered.targetFilePath == sourceFile.filePath
            assert self.fileRegistered.targetFileName == sourceFile.fileName
            assert self.fileRegistered.targetFileSize == sourceFile.fileSize
            assert self.fileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileRegistered.targetId == 55
            assert self.fileRegistered.targetFileSize == sourceFile.fileSize

        self.fileRegistered.lock()
        assert self.fileRegistered.set_target_from_file(sourceFile) == False
        assert self.fileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileRegistered.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileRegistered.targetFilePath == "data/updated.txt"
        assert self.fileRegistered.targetFileName == "updated.txt"
        assert self.fileRegistered.targetFileSize == 88
        assert self.fileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileRegistered.targetId == 43
        assert self.fileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            eventType="fileStorageEvent_identity",
            event="file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file registered event_identity",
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
                FileRegistered.__init_from_dict__(instance.to_dict()),
                FileRegistered.__init_from_json__(instance.to_json()),
                FileRegistered.__init_from_bytes__(instance.to_bytes())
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
