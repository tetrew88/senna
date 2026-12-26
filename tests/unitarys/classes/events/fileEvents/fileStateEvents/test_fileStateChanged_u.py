"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateChanged import *

class Test_fileStateChanged_u(unittest.TestCase):
    """
        testing class of the FileStateChanged

            attribute:
                fileStateChanged: class to test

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
        self.fileStateChanged = FileStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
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
            eventType="fileStateChanged",
            event="file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileStateChanged, FileStateChanged)
        assert isinstance(self.fileStateChanged, FileStateEvent)
        assert isinstance(self.fileStateChanged, ClassStateEvent)
        assert isinstance(self.fileStateChanged, FileEvent)
        assert isinstance(self.fileStateChanged, ClassEvent)
        assert isinstance(self.fileStateChanged, Event)
        assert isinstance(self.fileStateChanged, MainClass)
        assert isinstance(self.fileStateChanged, Exception)

        assert self.fileStateChanged.id == 1
        assert self.fileStateChanged.stateName == "isActive"
        assert self.fileStateChanged.oldState == "False"
        assert self.fileStateChanged.newState == "True"
        assert self.fileStateChanged.targetFilePath == "data/report.txt"
        assert self.fileStateChanged.targetFileName == "report.txt"
        assert self.fileStateChanged.targetFileSize == 100
        assert self.fileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileStateChanged.targetId == 42
        assert self.fileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.fileStateChanged.targetClassName == "TestTargetFile"
        assert self.fileStateChanged.targetClassId == 10
        assert self.fileStateChanged.targetClassCode == 0x100
        assert self.fileStateChanged.eventType == "fileStateChanged"
        assert self.fileStateChanged.event == "file state changed"
        assert self.fileStateChanged.classType == "FileStateChanged"
        assert self.fileStateChanged.className == "FileStateChanged"
        assert self.fileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = FileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "fileStateEvent"
        assert defaultFileStateChanged.event == "file state changed"
        assert defaultFileStateChanged.classType == "FileStateChanged"
        assert defaultFileStateChanged.className == "FileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(FileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(FileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            FileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            FileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            FileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            FileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileStateChanged.to_dict()
        createdEvent = FileStateChanged.__init_from_dict__(validDict)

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
        assert createdEvent.eventType == "fileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileStateChanged.to_json()
        createdEvent = FileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.fileStateChanged.id
        assert createdEvent.stateName == self.fileStateChanged.stateName
        assert createdEvent.oldState == self.fileStateChanged.oldState
        assert createdEvent.newState == self.fileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileStateChanged.to_bytes()
        createdEvent = FileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.fileStateChanged.id
        assert createdEvent.stateName == self.fileStateChanged.stateName
        assert createdEvent.oldState == self.fileStateChanged.oldState
        assert createdEvent.newState == self.fileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileStateChanged.set_target_from_file, self.fileStateChanged.set_target_from_instance):
            self.fileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileStateChanged.targetId == 55
            assert self.fileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.fileStateChanged.targetClassName == "CustomFile"
            assert self.fileStateChanged.targetClassId == 12
            assert self.fileStateChanged.targetClassCode == 0x120
            assert self.fileStateChanged.targetFilePath == sourceFile.filePath
            assert self.fileStateChanged.targetFileName == sourceFile.fileName
            assert self.fileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.fileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileStateChanged.targetId == 55
            assert self.fileStateChanged.targetFileSize == sourceFile.fileSize

        self.fileStateChanged.lock()
        assert self.fileStateChanged.set_target_from_file(sourceFile) == False
        assert self.fileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileStateChanged.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileStateChanged.targetFilePath == "data/updated.txt"
        assert self.fileStateChanged.targetFileName == "updated.txt"
        assert self.fileStateChanged.targetFileSize == 88
        assert self.fileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileStateChanged.targetId == 43
        assert self.fileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file state changed event_identity",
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
                FileStateChanged.__init_from_dict__(instance.to_dict()),
                FileStateChanged.__init_from_json__(instance.to_json()),
                FileStateChanged.__init_from_bytes__(instance.to_bytes())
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
