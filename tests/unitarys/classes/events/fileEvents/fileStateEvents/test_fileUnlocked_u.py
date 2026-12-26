"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileUnlocked import *

class Test_fileUnlocked_u(unittest.TestCase):
    """
        testing class of the FileUnlocked

            attribute:
                fileUnlocked: class to test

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
        self.fileUnlocked = FileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="fileUnlocked",
            event="file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileUnlocked, FileUnlocked)
        assert isinstance(self.fileUnlocked, FileStateChanged)
        assert isinstance(self.fileUnlocked, FileStateEvent)
        assert isinstance(self.fileUnlocked, ClassStateEvent)
        assert isinstance(self.fileUnlocked, FileEvent)
        assert isinstance(self.fileUnlocked, ClassEvent)
        assert isinstance(self.fileUnlocked, Event)
        assert isinstance(self.fileUnlocked, MainClass)
        assert isinstance(self.fileUnlocked, Exception)

        assert self.fileUnlocked.id == 1
        assert self.fileUnlocked.stateName == "readOnly"
        assert self.fileUnlocked.oldState == "True"
        assert self.fileUnlocked.newState == "False"
        assert self.fileUnlocked.targetFilePath == "data/report.txt"
        assert self.fileUnlocked.targetFileName == "report.txt"
        assert self.fileUnlocked.targetFileSize == 100
        assert self.fileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileUnlocked.targetId == 42
        assert self.fileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.fileUnlocked.targetClassName == "TestTargetFile"
        assert self.fileUnlocked.targetClassId == 10
        assert self.fileUnlocked.targetClassCode == 0x100
        assert self.fileUnlocked.eventType == "fileUnlocked"
        assert self.fileUnlocked.event == "file unlocked"
        assert self.fileUnlocked.classType == "FileUnlocked"
        assert self.fileUnlocked.className == "FileUnlocked"
        assert self.fileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = FileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "fileStateEvent"
        assert defaultFileUnlocked.event == "file unlocked"
        assert defaultFileUnlocked.classType == "FileUnlocked"
        assert defaultFileUnlocked.className == "FileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(FileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(FileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            FileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            FileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            FileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            FileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileUnlocked.to_dict()
        createdEvent = FileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "fileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileUnlocked.to_json()
        createdEvent = FileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.fileUnlocked.id
        assert createdEvent.stateName == self.fileUnlocked.stateName
        assert createdEvent.oldState == self.fileUnlocked.oldState
        assert createdEvent.newState == self.fileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileUnlocked.to_bytes()
        createdEvent = FileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.fileUnlocked.id
        assert createdEvent.stateName == self.fileUnlocked.stateName
        assert createdEvent.oldState == self.fileUnlocked.oldState
        assert createdEvent.newState == self.fileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileUnlocked.set_target_from_file, self.fileUnlocked.set_target_from_instance):
            self.fileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileUnlocked.targetId == 55
            assert self.fileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.fileUnlocked.targetClassName == "CustomFile"
            assert self.fileUnlocked.targetClassId == 12
            assert self.fileUnlocked.targetClassCode == 0x120
            assert self.fileUnlocked.targetFilePath == sourceFile.filePath
            assert self.fileUnlocked.targetFileName == sourceFile.fileName
            assert self.fileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.fileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileUnlocked.targetId == 55
            assert self.fileUnlocked.targetFileSize == sourceFile.fileSize

        self.fileUnlocked.lock()
        assert self.fileUnlocked.set_target_from_file(sourceFile) == False
        assert self.fileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileUnlocked.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileUnlocked.targetFilePath == "data/updated.txt"
        assert self.fileUnlocked.targetFileName == "updated.txt"
        assert self.fileUnlocked.targetFileSize == 88
        assert self.fileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileUnlocked.targetId == 43
        assert self.fileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateEvent_identity",
            event="file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file unlocked event_identity",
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
                FileUnlocked.__init_from_dict__(instance.to_dict()),
                FileUnlocked.__init_from_json__(instance.to_json()),
                FileUnlocked.__init_from_bytes__(instance.to_bytes())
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
