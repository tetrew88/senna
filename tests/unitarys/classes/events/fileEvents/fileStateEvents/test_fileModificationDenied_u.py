"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileModificationDenied import *

class Test_fileModificationDenied_u(unittest.TestCase):
    """
        testing class of the FileModificationDenied

            attribute:
                fileModificationDenied: class to test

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
        self.fileModificationDenied = FileModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="True",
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
            eventType="fileStateEvent",
            event="file modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileModificationDenied, FileModificationDenied)
        assert isinstance(self.fileModificationDenied, FileStateEvent)
        assert isinstance(self.fileModificationDenied, ClassStateEvent)
        assert isinstance(self.fileModificationDenied, FileEvent)
        assert isinstance(self.fileModificationDenied, ClassEvent)
        assert isinstance(self.fileModificationDenied, Event)
        assert isinstance(self.fileModificationDenied, MainClass)
        assert isinstance(self.fileModificationDenied, Exception)

        assert self.fileModificationDenied.id == 1
        assert self.fileModificationDenied.stateName == "readOnly"
        assert self.fileModificationDenied.oldState == "True"
        assert self.fileModificationDenied.newState == "True"
        assert self.fileModificationDenied.targetFilePath == "data/report.txt"
        assert self.fileModificationDenied.targetFileName == "report.txt"
        assert self.fileModificationDenied.targetFileSize == 100
        assert self.fileModificationDenied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileModificationDenied.targetId == 42
        assert self.fileModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.fileModificationDenied.eventType == "fileStateEvent"
        assert self.fileModificationDenied.event == "file modification denied"
        assert self.fileModificationDenied.classType == "FileModificationDenied"
        assert self.fileModificationDenied.className == "FileModificationDenied"
        assert self.fileModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileStateEvent"
        assert defaultEvt.event == "file modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "FileModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileModificationDenied):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            FileModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            FileModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            FileModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileModificationDenied.to_dict()
        createdEvent = FileModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileModificationDenied.to_json()
        createdEvent = FileModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileModificationDenied.to_bytes()
        createdEvent = FileModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileModificationDenied.set_target_from_file, self.fileModificationDenied.set_target_from_instance):
            self.fileModificationDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileModificationDenied.targetId == 55
            assert self.fileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.fileModificationDenied.targetClassName == "CustomFile"
            assert self.fileModificationDenied.targetClassId == 12
            assert self.fileModificationDenied.targetClassCode == 0x120
            assert self.fileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.fileModificationDenied.targetFileName == sourceFile.fileName
            assert self.fileModificationDenied.targetFileSize == sourceFile.fileSize
            assert self.fileModificationDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileModificationDenied.targetId == 55
            assert self.fileModificationDenied.targetFileSize == sourceFile.fileSize

        self.fileModificationDenied.lock()
        assert self.fileModificationDenied.set_target_from_file(sourceFile) == False
        assert self.fileModificationDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileModificationDenied.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileModificationDenied.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileModificationDenied.targetFilePath == "data/updated.txt"
        assert self.fileModificationDenied.targetFileName == "updated.txt"
        assert self.fileModificationDenied.targetFileSize == 88
        assert self.fileModificationDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileModificationDenied.targetId == 43
        assert self.fileModificationDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="True_identity",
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
            event="file modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileModificationDenied_identity",
            description="instance of file modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file modification denied event_identity",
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
                FileModificationDenied.__init_from_dict__(instance.to_dict()),
                FileModificationDenied.__init_from_json__(instance.to_json()),
                FileModificationDenied.__init_from_bytes__(instance.to_bytes())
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
