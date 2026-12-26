"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWritten import *

class Test_fileWritten_u(unittest.TestCase):
    """
        testing class of the FileWritten

            attribute:
                fileWritten: class to test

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
        self.fileWritten = FileWritten(
            id=1,
            targetFilePath="data/report.txt",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.txt",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileWriteEvent",
            event="file written",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileWritten",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileWritten",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileWritten, FileWritten)
        assert isinstance(self.fileWritten, FileWriteEvent)
        assert isinstance(self.fileWritten, FileOperationEvent)
        assert isinstance(self.fileWritten, FileEvent)
        assert isinstance(self.fileWritten, ClassEvent)
        assert isinstance(self.fileWritten, Event)
        assert isinstance(self.fileWritten, MainClass)
        assert isinstance(self.fileWritten, Exception)

        assert self.fileWritten.id == 1
        assert self.fileWritten.targetFilePath == "data/report.txt"
        assert self.fileWritten.fileAction == "write"
        assert self.fileWritten.targetFileSize == 100
        assert self.fileWritten.targetFileName == "report.txt"
        assert self.fileWritten.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileWritten.targetId == 42
        assert self.fileWritten.targetClassUuid == "test-target-uuid-1234"
        assert self.fileWritten.eventType == "fileWriteEvent"
        assert self.fileWritten.event == "file written"
        assert self.fileWritten.classType == "FileWritten"
        assert self.fileWritten.className == "FileWritten"
        assert self.fileWritten.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileWritten(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "write"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileWriteEvent"
        assert defaultEvt.event == "file written"
        assert defaultEvt.classType == "FileWritten"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileWritten):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileWritten(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileWritten(fileAction=123)
        with self.assertRaises(TypeError):
            FileWritten(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileWritten.to_dict()
        createdEvent = FileWritten.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileWritten.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileWritten.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileWritten.to_json()
        createdEvent = FileWritten.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileWritten.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileWritten.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileWritten.to_bytes()
        createdEvent = FileWritten.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileWritten.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileWritten.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileWritten.set_target_from_file, self.fileWritten.set_target_from_instance):
            self.fileWritten.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileWritten.targetId == 55
            assert self.fileWritten.targetClassUuid == sourceFile.uuid
            assert self.fileWritten.targetClassName == "CustomFile"
            assert self.fileWritten.targetClassId == 12
            assert self.fileWritten.targetClassCode == 0x120
            assert self.fileWritten.targetFileSize == sourceFile.fileSize
            assert self.fileWritten.targetFilePath == sourceFile.filePath
            assert self.fileWritten.targetFileName == sourceFile.fileName
            assert self.fileWritten.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.fileWritten.lock()
        assert self.fileWritten.set_target_from_file(sourceFile) == False
        assert self.fileWritten.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileWritten.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileWritten.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileWritten.targetFileSize == 88
        assert self.fileWritten.targetFilePath == "data/updated.txt"
        assert self.fileWritten.targetFileName == "updated.txt"
        assert self.fileWritten.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileWritten.targetId == 43
        assert self.fileWritten.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileWritten(
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="file written_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of file written event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file written event_identity",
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
                FileWritten.__init_from_dict__(instance.to_dict()),
                FileWritten.__init_from_json__(instance.to_json()),
                FileWritten.__init_from_bytes__(instance.to_bytes())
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
