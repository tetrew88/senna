"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileConformityChecked import *

class Test_fileConformityChecked_u(unittest.TestCase):
    """
        testing class of the FileConformityChecked

            attribute:
                fileConformityChecked: class to test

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
        self.fileConformityChecked = FileConformityChecked(
            id=1,
            stateName="isConform",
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
            eventType="fileStateEvent",
            event="file conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileConformityChecked, FileConformityChecked)
        assert isinstance(self.fileConformityChecked, FileStateChanged)
        assert isinstance(self.fileConformityChecked, FileStateEvent)
        assert isinstance(self.fileConformityChecked, ClassStateEvent)
        assert isinstance(self.fileConformityChecked, FileEvent)
        assert isinstance(self.fileConformityChecked, ClassEvent)
        assert isinstance(self.fileConformityChecked, Event)
        assert isinstance(self.fileConformityChecked, MainClass)
        assert isinstance(self.fileConformityChecked, Exception)

        assert self.fileConformityChecked.id == 1
        assert self.fileConformityChecked.stateName == "isConform"
        assert self.fileConformityChecked.oldState == "False"
        assert self.fileConformityChecked.newState == "True"
        assert self.fileConformityChecked.targetFilePath == "data/report.txt"
        assert self.fileConformityChecked.targetFileName == "report.txt"
        assert self.fileConformityChecked.targetFileSize == 100
        assert self.fileConformityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileConformityChecked.targetId == 42
        assert self.fileConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.fileConformityChecked.eventType == "fileStateEvent"
        assert self.fileConformityChecked.event == "file conformity checked"
        assert self.fileConformityChecked.classType == "FileConformityChecked"
        assert self.fileConformityChecked.className == "FileConformityChecked"
        assert self.fileConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileStateEvent"
        assert defaultEvt.event == "file conformity checked"
        assert defaultEvt.classType == "FileConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileConformityChecked):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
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
            FileConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            FileConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            FileConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            FileConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileConformityChecked.to_dict()
        createdEvent = FileConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileConformityChecked.to_json()
        createdEvent = FileConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileConformityChecked.to_bytes()
        createdEvent = FileConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileConformityChecked.set_target_from_file, self.fileConformityChecked.set_target_from_instance):
            self.fileConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileConformityChecked.targetId == 55
            assert self.fileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.fileConformityChecked.targetClassName == "CustomFile"
            assert self.fileConformityChecked.targetClassId == 12
            assert self.fileConformityChecked.targetClassCode == 0x120
            assert self.fileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.fileConformityChecked.targetFileName == sourceFile.fileName
            assert self.fileConformityChecked.targetFileSize == sourceFile.fileSize
            assert self.fileConformityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileConformityChecked.targetId == 55
            assert self.fileConformityChecked.targetFileSize == sourceFile.fileSize

        self.fileConformityChecked.lock()
        assert self.fileConformityChecked.set_target_from_file(sourceFile) == False
        assert self.fileConformityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileConformityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileConformityChecked.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileConformityChecked.targetFilePath == "data/updated.txt"
        assert self.fileConformityChecked.targetFileName == "updated.txt"
        assert self.fileConformityChecked.targetFileSize == 88
        assert self.fileConformityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileConformityChecked.targetId == 43
        assert self.fileConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileConformityChecked(
            stateName="isConform_identity",
            oldState="False_identity",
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
            event="file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file conformity checked event_identity",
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
                FileConformityChecked.__init_from_dict__(instance.to_dict()),
                FileConformityChecked.__init_from_json__(instance.to_json()),
                FileConformityChecked.__init_from_bytes__(instance.to_bytes())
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
