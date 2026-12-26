"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagRemoved import *

class Test_fileTagRemoved_u(unittest.TestCase):
    """
        testing class of the FileTagRemoved

            attribute:
                fileTagRemoved: class to test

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
        self.fileTagRemoved = FileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="fileTagRemoved",
            event="file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileTagRemoved, FileTagRemoved)
        assert isinstance(self.fileTagRemoved, FileTagsEvent)
        assert isinstance(self.fileTagRemoved, ClassTagsEvent)
        assert isinstance(self.fileTagRemoved, FileEvent)
        assert isinstance(self.fileTagRemoved, ClassEvent)
        assert isinstance(self.fileTagRemoved, Event)
        assert isinstance(self.fileTagRemoved, MainClass)
        assert isinstance(self.fileTagRemoved, Exception)

        assert self.fileTagRemoved.id == 1
        assert self.fileTagRemoved.targetTag == "deprecated_tag"
        assert self.fileTagRemoved.tagAction == "removed"
        assert self.fileTagRemoved.targetFilePath == "data/report.txt"
        assert self.fileTagRemoved.targetFileName == "report.txt"
        assert self.fileTagRemoved.targetFileSize == 100
        assert self.fileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileTagRemoved.targetId == 42
        assert self.fileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.fileTagRemoved.targetClassName == "TestTargetFile"
        assert self.fileTagRemoved.targetClassId == 10
        assert self.fileTagRemoved.targetClassCode == 0x100
        assert self.fileTagRemoved.eventType == "fileTagRemoved"
        assert self.fileTagRemoved.event == "file tag removed"
        assert self.fileTagRemoved.classType == "FileTagRemoved"
        assert self.fileTagRemoved.className == "FileTagRemoved"
        assert self.fileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = FileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "fileTagsEvent"
        assert defaultFileTagRemoved.event == "file tag removed"
        assert defaultFileTagRemoved.classType == "FileTagRemoved"
        assert defaultFileTagRemoved.className == "FileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(FileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(FileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            FileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            FileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            FileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTagRemoved.to_dict()
        createdEvent = FileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "fileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTagRemoved.to_json()
        createdEvent = FileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagRemoved.id
        assert createdEvent.targetTag == self.fileTagRemoved.targetTag
        assert createdEvent.tagAction == self.fileTagRemoved.tagAction
        assert createdEvent.targetId == self.fileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTagRemoved.to_bytes()
        createdEvent = FileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagRemoved.id
        assert createdEvent.targetTag == self.fileTagRemoved.targetTag
        assert createdEvent.tagAction == self.fileTagRemoved.tagAction
        assert createdEvent.targetId == self.fileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileTagRemoved.set_target_from_file, self.fileTagRemoved.set_target_from_instance):
            self.fileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTagRemoved.targetId == 55
            assert self.fileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.fileTagRemoved.targetClassName == "CustomFile"
            assert self.fileTagRemoved.targetClassId == 12
            assert self.fileTagRemoved.targetClassCode == 0x120
            assert self.fileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.fileTagRemoved.targetFileName == sourceFile.fileName
            assert self.fileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.fileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTagRemoved.targetId == 55
            assert self.fileTagRemoved.targetFileSize == sourceFile.fileSize

        self.fileTagRemoved.lock()
        assert self.fileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.fileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTagRemoved.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTagRemoved.targetFilePath == "data/updated.txt"
        assert self.fileTagRemoved.targetFileName == "updated.txt"
        assert self.fileTagRemoved.targetFileSize == 88
        assert self.fileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTagRemoved.targetId == 43
        assert self.fileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file tag removed event_identity",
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
                FileTagRemoved.__init_from_dict__(instance.to_dict()),
                FileTagRemoved.__init_from_json__(instance.to_json()),
                FileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
