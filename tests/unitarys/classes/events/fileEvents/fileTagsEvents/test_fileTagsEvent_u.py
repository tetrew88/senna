"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagsEvent import *

class Test_fileTagsEvent_u(unittest.TestCase):
    """
        testing class of the FileTagsEvent

            attribute:
                fileTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileTagsEvent = FileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="fileTagsEvent",
            event="file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileTagsEvent, FileTagsEvent)
        assert isinstance(self.fileTagsEvent, ClassTagsEvent)
        assert isinstance(self.fileTagsEvent, FileEvent)
        assert isinstance(self.fileTagsEvent, ClassEvent)
        assert isinstance(self.fileTagsEvent, Event)
        assert isinstance(self.fileTagsEvent, MainClass)
        assert isinstance(self.fileTagsEvent, Exception)

        assert self.fileTagsEvent.id == 1
        assert self.fileTagsEvent.tagAction == "added"
        assert self.fileTagsEvent.targetTag == "critical_sensor"
        assert self.fileTagsEvent.targetFilePath == "data/report.txt"
        assert self.fileTagsEvent.targetFileName == "report.txt"
        assert self.fileTagsEvent.targetFileSize == 100
        assert self.fileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileTagsEvent.targetId == 42
        assert self.fileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileTagsEvent.targetClassName == "TestTargetFile"
        assert self.fileTagsEvent.targetClassId == 10
        assert self.fileTagsEvent.targetClassCode == 0x100
        assert self.fileTagsEvent.eventType == "fileTagsEvent"
        assert self.fileTagsEvent.event == "file tags event"
        assert self.fileTagsEvent.classType == "FileTagsEvent"
        assert self.fileTagsEvent.className == "FileTagsEvent"
        assert self.fileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = FileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "fileTagsEvent"
        assert defaultFileTagsEvent.event == "file tags event"
        assert defaultFileTagsEvent.classType == "FileTagsEvent"
        assert defaultFileTagsEvent.className == "FileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(FileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            FileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            FileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            FileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTagsEvent.to_dict()
        createdEvent = FileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTagsEvent.to_json()
        createdEvent = FileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagsEvent.id
        assert createdEvent.tagAction == self.fileTagsEvent.tagAction
        assert createdEvent.targetTag == self.fileTagsEvent.targetTag
        assert createdEvent.targetId == self.fileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTagsEvent.to_bytes()
        createdEvent = FileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.fileTagsEvent.id
        assert createdEvent.tagAction == self.fileTagsEvent.tagAction
        assert createdEvent.targetTag == self.fileTagsEvent.targetTag
        assert createdEvent.targetId == self.fileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.fileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.fileTagsEvent.tagAction = "removed"
        assert self.fileTagsEvent.tagAction == "removed"

        self.fileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileTagsEvent.tagAction = "updated"
        self.fileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.fileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.fileTagsEvent.targetTag = "maintenance_mode"
        assert self.fileTagsEvent.targetTag == "maintenance_mode"

        self.fileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileTagsEvent.targetTag = "blocked"
        self.fileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.fileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.fileTagsEvent, "_tagAction", new=123):
            assert self.fileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.fileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.fileTagsEvent, "_targetTag", new=123):
            assert self.fileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.fileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.fileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileTagsEvent.update(updateData) == True
        assert self.fileTagsEvent.id == 99
        assert self.fileTagsEvent.tagAction == "removed"
        assert self.fileTagsEvent.targetTag == "obsolete_tag"
        assert self.fileTagsEvent.targetId == 88

        assert self.fileTagsEvent.update(False) == False
        assert self.fileTagsEvent.update({"unknownOnly": 123}) == False

        self.fileTagsEvent._readOnly = True
        assert self.fileTagsEvent.update(updateData) == False
        self.fileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.fileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileTagsEvent, 'check_conformity', return_value=False):
            assert self.fileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.fileTagsEvent.from_dict(data) == True
        assert self.fileTagsEvent.tagAction == "updated"
        assert self.fileTagsEvent.targetTag == "new_tag"

        assert self.fileTagsEvent.from_dict(False) == False
        assert self.fileTagsEvent.from_dict({"bad": "dict"}) == False

        self.fileTagsEvent._readOnly = True
        assert self.fileTagsEvent.from_dict(data) == False
        self.fileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.fileTagsEvent) == "class not conform"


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

        for setTarget in (self.fileTagsEvent.set_target_from_file, self.fileTagsEvent.set_target_from_instance):
            self.fileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTagsEvent.targetId == 55
            assert self.fileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.fileTagsEvent.targetClassName == "CustomFile"
            assert self.fileTagsEvent.targetClassId == 12
            assert self.fileTagsEvent.targetClassCode == 0x120
            assert self.fileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.fileTagsEvent.targetFileName == sourceFile.fileName
            assert self.fileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.fileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTagsEvent.targetId == 55
            assert self.fileTagsEvent.targetFileSize == sourceFile.fileSize

        self.fileTagsEvent.lock()
        assert self.fileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.fileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTagsEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTagsEvent.targetFilePath == "data/updated.txt"
        assert self.fileTagsEvent.targetFileName == "updated.txt"
        assert self.fileTagsEvent.targetFileSize == 88
        assert self.fileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTagsEvent.targetId == 43
        assert self.fileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileTagsEvent, attrName, new=badValue):
                assert self.fileTagsEvent.check_attributes_conformity() == False
                assert self.fileTagsEvent.to_dict() == {}
                assert str(self.fileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileTagsEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            event="file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file tags event_identity",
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
                FileTagsEvent.__init_from_dict__(instance.to_dict()),
                FileTagsEvent.__init_from_json__(instance.to_json()),
                FileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
