"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileOperationEvent import *

class Test_fileOperationEvent_u(unittest.TestCase):
    """
        testing class of the FileOperationEvent

            attribute:
                fileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileOperationEvent = FileOperationEvent(
            id=1,
            targetFilePath="data/report.txt",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.txt",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileOperationEvent",
            event="file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileOperationEvent, FileOperationEvent)
        assert isinstance(self.fileOperationEvent, FileEvent)
        assert isinstance(self.fileOperationEvent, ClassEvent)
        assert isinstance(self.fileOperationEvent, Event)
        assert isinstance(self.fileOperationEvent, MainClass)
        assert isinstance(self.fileOperationEvent, Exception)

        assert self.fileOperationEvent.id == 1
        assert self.fileOperationEvent.targetFilePath == "data/report.txt"
        assert self.fileOperationEvent.fileAction == "read"
        assert self.fileOperationEvent.targetFileSize == 100
        assert self.fileOperationEvent.targetFileName == "report.txt"
        assert self.fileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileOperationEvent.targetId == 42
        assert self.fileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileOperationEvent.eventType == "fileOperationEvent"
        assert self.fileOperationEvent.event == "file operation event"
        assert self.fileOperationEvent.classType == "FileOperationEvent"
        assert self.fileOperationEvent.className == "FileOperationEvent"
        assert self.fileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileOperationEvent"
        assert defaultEvt.event == "file operation event"
        assert defaultEvt.classType == "FileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            FileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileOperationEvent.to_dict()
        createdEvent = FileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileOperationEvent.to_json()
        createdEvent = FileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileOperationEvent.to_bytes()
        createdEvent = FileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.fileOperationEvent.targetFilePath == "data/report.txt"

    def test_targetFilePath_setter(self):
        self.fileOperationEvent.targetFilePath = "updated"
        assert self.fileOperationEvent.targetFilePath == "updated"

        self.fileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileOperationEvent.targetFilePath = "blocked"
        self.fileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.fileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.fileOperationEvent.fileAction = "updated"
        assert self.fileOperationEvent.fileAction == "updated"

        self.fileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileOperationEvent.fileAction = "blocked"
        self.fileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.fileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.fileOperationEvent, "_targetFilePath", new=123):
            assert self.fileOperationEvent.check_targetFilePath_conformity() == False
            assert self.fileOperationEvent.check_attributes_conformity() == False
            assert self.fileOperationEvent.to_dict() == {}
            assert str(self.fileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.fileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.fileOperationEvent, "_fileAction", new=123):
            assert self.fileOperationEvent.check_fileAction_conformity() == False
            assert self.fileOperationEvent.check_attributes_conformity() == False
            assert self.fileOperationEvent.to_dict() == {}
            assert str(self.fileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.fileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileOperationEvent.update(updateData) == True
        assert self.fileOperationEvent.id == 99
        assert self.fileOperationEvent.targetFilePath == "updated_path"
        assert self.fileOperationEvent.fileAction == "updated_fileAction"
        assert self.fileOperationEvent.targetId == 88

        assert self.fileOperationEvent.update(False) == False
        assert self.fileOperationEvent.update({"unknownOnly": 123}) == False

        self.fileOperationEvent._readOnly = True
        assert self.fileOperationEvent.update(updateData) == False
        self.fileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.fileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.fileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.fileOperationEvent.from_dict(data) == True
        assert self.fileOperationEvent.targetFilePath == "loaded_path"
        assert self.fileOperationEvent.fileAction == "loaded_fileAction"

        assert self.fileOperationEvent.from_dict(False) == False
        assert self.fileOperationEvent.from_dict({"bad": "dict"}) == False

        self.fileOperationEvent._readOnly = True
        assert self.fileOperationEvent.from_dict(data) == False
        self.fileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.txt" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.fileOperationEvent.set_target_from_file, self.fileOperationEvent.set_target_from_instance):
            self.fileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileOperationEvent.targetId == 55
            assert self.fileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.fileOperationEvent.targetClassName == "CustomFile"
            assert self.fileOperationEvent.targetClassId == 12
            assert self.fileOperationEvent.targetClassCode == 0x120
            assert self.fileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.fileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.fileOperationEvent.targetFileName == sourceFile.fileName
            assert self.fileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.fileOperationEvent.lock()
        assert self.fileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.fileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileOperationEvent.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileOperationEvent.targetFileSize == 88
        assert self.fileOperationEvent.targetFilePath == "data/updated.txt"
        assert self.fileOperationEvent.targetFileName == "updated.txt"
        assert self.fileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileOperationEvent.targetId == 43
        assert self.fileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file operation event_identity",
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
                FileOperationEvent.__init_from_dict__(instance.to_dict()),
                FileOperationEvent.__init_from_json__(instance.to_json()),
                FileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
