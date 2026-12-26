"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileDescriptionUpdated import *

class Test_fileDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the FileDescriptionUpdated

            attribute:
                fileDescriptionUpdated: class to test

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
        self.fileDescriptionUpdated = FileDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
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
            eventType="fileMetadataEvent",
            event="file description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileDescriptionUpdated, FileDescriptionUpdated)
        assert isinstance(self.fileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.fileDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.fileDescriptionUpdated, FileEvent)
        assert isinstance(self.fileDescriptionUpdated, ClassEvent)
        assert isinstance(self.fileDescriptionUpdated, Event)
        assert isinstance(self.fileDescriptionUpdated, MainClass)
        assert isinstance(self.fileDescriptionUpdated, Exception)

        assert self.fileDescriptionUpdated.id == 1
        assert self.fileDescriptionUpdated.metadataField == "description"
        assert self.fileDescriptionUpdated.modifiedKeys == []
        assert self.fileDescriptionUpdated.targetFilePath == "data/report.txt"
        assert self.fileDescriptionUpdated.targetFileName == "report.txt"
        assert self.fileDescriptionUpdated.targetFileSize == 100
        assert self.fileDescriptionUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileDescriptionUpdated.targetId == 42
        assert self.fileDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.fileDescriptionUpdated.eventType == "fileMetadataEvent"
        assert self.fileDescriptionUpdated.event == "file description updated"
        assert self.fileDescriptionUpdated.classType == "FileDescriptionUpdated"
        assert self.fileDescriptionUpdated.className == "FileDescriptionUpdated"
        assert self.fileDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileMetadataEvent"
        assert defaultEvt.event == "file description updated"
        assert defaultEvt.classType == "FileDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileDescriptionUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FileDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FileDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileDescriptionUpdated.to_dict()
        createdEvent = FileDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileDescriptionUpdated.to_json()
        createdEvent = FileDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileDescriptionUpdated.to_bytes()
        createdEvent = FileDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileDescriptionUpdated.set_target_from_file, self.fileDescriptionUpdated.set_target_from_instance):
            self.fileDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileDescriptionUpdated.targetId == 55
            assert self.fileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.fileDescriptionUpdated.targetClassName == "CustomFile"
            assert self.fileDescriptionUpdated.targetClassId == 12
            assert self.fileDescriptionUpdated.targetClassCode == 0x120
            assert self.fileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.fileDescriptionUpdated.targetFileName == sourceFile.fileName
            assert self.fileDescriptionUpdated.targetFileSize == sourceFile.fileSize
            assert self.fileDescriptionUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileDescriptionUpdated.targetId == 55
            assert self.fileDescriptionUpdated.targetFileSize == sourceFile.fileSize

        self.fileDescriptionUpdated.lock()
        assert self.fileDescriptionUpdated.set_target_from_file(sourceFile) == False
        assert self.fileDescriptionUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileDescriptionUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileDescriptionUpdated.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileDescriptionUpdated.targetFilePath == "data/updated.txt"
        assert self.fileDescriptionUpdated.targetFileName == "updated.txt"
        assert self.fileDescriptionUpdated.targetFileSize == 88
        assert self.fileDescriptionUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileDescriptionUpdated.targetId == 43
        assert self.fileDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            event="file description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDescriptionUpdated_identity",
            description="instance of file description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file description updated event_identity",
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
                FileDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                FileDescriptionUpdated.__init_from_json__(instance.to_json()),
                FileDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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
