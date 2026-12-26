"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileExtraDataUpdated import *

class Test_fileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the FileExtraDataUpdated

            attribute:
                fileExtraDataUpdated: class to test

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
        self.fileExtraDataUpdated = FileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileExtraDataUpdated",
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
        assert isinstance(self.fileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.fileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.fileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.fileExtraDataUpdated, FileEvent)
        assert isinstance(self.fileExtraDataUpdated, ClassEvent)
        assert isinstance(self.fileExtraDataUpdated, Event)
        assert isinstance(self.fileExtraDataUpdated, MainClass)
        assert isinstance(self.fileExtraDataUpdated, Exception)

        assert self.fileExtraDataUpdated.id == 1
        assert self.fileExtraDataUpdated.metadataField == "extraData"
        assert self.fileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.fileExtraDataUpdated.targetFilePath == "data/report.txt"
        assert self.fileExtraDataUpdated.targetFileName == "report.txt"
        assert self.fileExtraDataUpdated.targetFileSize == 100
        assert self.fileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileExtraDataUpdated.targetId == 42
        assert self.fileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.fileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.fileExtraDataUpdated.targetClassId == 10
        assert self.fileExtraDataUpdated.targetClassCode == 0x100
        assert self.fileExtraDataUpdated.eventType == "fileMetadataEvent"
        assert self.fileExtraDataUpdated.event == "file extra data updated"
        assert self.fileExtraDataUpdated.classType == "FileExtraDataUpdated"
        assert self.fileExtraDataUpdated.className == "FileExtraDataUpdated"
        assert self.fileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "fileMetadataEvent"
        assert defaultEvt.event == "file extra data updated"
        assert defaultEvt.classType == "FileExtraDataUpdated"
        assert defaultEvt.className == "FileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileExtraDataUpdated):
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
            FileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileExtraDataUpdated.to_dict()
        createdEvent = FileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "fileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileExtraDataUpdated.to_json()
        createdEvent = FileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.fileExtraDataUpdated.id
        assert createdEvent.metadataField == self.fileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.fileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileExtraDataUpdated.to_bytes()
        createdEvent = FileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.fileExtraDataUpdated.id
        assert createdEvent.metadataField == self.fileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.fileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileExtraDataUpdated.set_target_from_file, self.fileExtraDataUpdated.set_target_from_instance):
            self.fileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileExtraDataUpdated.targetId == 55
            assert self.fileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.fileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.fileExtraDataUpdated.targetClassId == 12
            assert self.fileExtraDataUpdated.targetClassCode == 0x120
            assert self.fileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.fileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.fileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.fileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileExtraDataUpdated.targetId == 55
            assert self.fileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.fileExtraDataUpdated.lock()
        assert self.fileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.fileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileExtraDataUpdated.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileExtraDataUpdated.targetFilePath == "data/updated.txt"
        assert self.fileExtraDataUpdated.targetFileName == "updated.txt"
        assert self.fileExtraDataUpdated.targetFileSize == 88
        assert self.fileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileExtraDataUpdated.targetId == 43
        assert self.fileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file extra data updated event_identity",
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
                FileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                FileExtraDataUpdated.__init_from_json__(instance.to_json()),
                FileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
