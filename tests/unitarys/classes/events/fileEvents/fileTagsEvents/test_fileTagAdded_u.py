"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagAdded import *

class Test_fileTagAdded_u(unittest.TestCase):
    """
        testing class of the FileTagAdded

            attribute:
                fileTagAdded: class to test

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
        self.fileTagAdded = FileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="fileTagAdded",
            event="file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileTagAdded, FileTagAdded)
        assert isinstance(self.fileTagAdded, FileTagsEvent)
        assert isinstance(self.fileTagAdded, ClassTagsEvent)
        assert isinstance(self.fileTagAdded, FileEvent)
        assert isinstance(self.fileTagAdded, ClassEvent)
        assert isinstance(self.fileTagAdded, Event)
        assert isinstance(self.fileTagAdded, MainClass)
        assert isinstance(self.fileTagAdded, Exception)

        assert self.fileTagAdded.id == 1
        assert self.fileTagAdded.targetTag == "production_ready"
        assert self.fileTagAdded.tagAction == "added"
        assert self.fileTagAdded.targetFilePath == "data/report.txt"
        assert self.fileTagAdded.targetFileName == "report.txt"
        assert self.fileTagAdded.targetFileSize == 100
        assert self.fileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileTagAdded.targetId == 42
        assert self.fileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.fileTagAdded.targetClassName == "TestTargetFile"
        assert self.fileTagAdded.targetClassId == 10
        assert self.fileTagAdded.targetClassCode == 0x100
        assert self.fileTagAdded.eventType == "fileTagAdded"
        assert self.fileTagAdded.event == "file tag added"
        assert self.fileTagAdded.classType == "FileTagAdded"
        assert self.fileTagAdded.className == "FileTagAdded"
        assert self.fileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = FileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "fileTagsEvent"
        assert defaultFileTagAdded.event == "file tag added"
        assert defaultFileTagAdded.classType == "FileTagAdded"
        assert defaultFileTagAdded.className == "FileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(FileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(FileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            FileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            FileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            FileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTagAdded.to_dict()
        createdEvent = FileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileTagAdded)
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
        assert createdEvent.eventType == "fileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTagAdded.to_json()
        createdEvent = FileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagAdded.id
        assert createdEvent.targetTag == self.fileTagAdded.targetTag
        assert createdEvent.tagAction == self.fileTagAdded.tagAction
        assert createdEvent.targetId == self.fileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTagAdded.to_bytes()
        createdEvent = FileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagAdded.id
        assert createdEvent.targetTag == self.fileTagAdded.targetTag
        assert createdEvent.tagAction == self.fileTagAdded.tagAction
        assert createdEvent.targetId == self.fileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileTagAdded.set_target_from_file, self.fileTagAdded.set_target_from_instance):
            self.fileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTagAdded.targetId == 55
            assert self.fileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.fileTagAdded.targetClassName == "CustomFile"
            assert self.fileTagAdded.targetClassId == 12
            assert self.fileTagAdded.targetClassCode == 0x120
            assert self.fileTagAdded.targetFilePath == sourceFile.filePath
            assert self.fileTagAdded.targetFileName == sourceFile.fileName
            assert self.fileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.fileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTagAdded.targetId == 55
            assert self.fileTagAdded.targetFileSize == sourceFile.fileSize

        self.fileTagAdded.lock()
        assert self.fileTagAdded.set_target_from_file(sourceFile) == False
        assert self.fileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTagAdded.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTagAdded.targetFilePath == "data/updated.txt"
        assert self.fileTagAdded.targetFileName == "updated.txt"
        assert self.fileTagAdded.targetFileSize == 88
        assert self.fileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTagAdded.targetId == 43
        assert self.fileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file tag added event_identity",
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
                FileTagAdded.__init_from_dict__(instance.to_dict()),
                FileTagAdded.__init_from_json__(instance.to_json()),
                FileTagAdded.__init_from_bytes__(instance.to_bytes())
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
