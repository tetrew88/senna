"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsEvent import *

class Test_bytesLogFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTagsEvent

            attribute:
                bytesLogFileTagsEvent: class to test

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
        self.bytesLogFileTagsEvent = BytesLogFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileTagsEvent",
            event="bytes log file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTagsEvent",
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
        assert isinstance(self.bytesLogFileTagsEvent, BytesLogFileTagsEvent)
        assert isinstance(self.bytesLogFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.bytesLogFileTagsEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTagsEvent, ClassEvent)
        assert isinstance(self.bytesLogFileTagsEvent, Event)
        assert isinstance(self.bytesLogFileTagsEvent, MainClass)
        assert isinstance(self.bytesLogFileTagsEvent, Exception)

        assert self.bytesLogFileTagsEvent.id == 1
        assert self.bytesLogFileTagsEvent.tagAction == "added"
        assert self.bytesLogFileTagsEvent.targetTag == "critical_sensor"
        assert self.bytesLogFileTagsEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileTagsEvent.targetFileName == "report.log"
        assert self.bytesLogFileTagsEvent.targetFileSize == 100
        assert self.bytesLogFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileTagsEvent.targetId == 42
        assert self.bytesLogFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.bytesLogFileTagsEvent.targetClassId == 10
        assert self.bytesLogFileTagsEvent.targetClassCode == 0x100
        assert self.bytesLogFileTagsEvent.eventType == "bytesLogFileTagsEvent"
        assert self.bytesLogFileTagsEvent.event == "bytes log file tags event"
        assert self.bytesLogFileTagsEvent.classType == "BytesLogFileTagsEvent"
        assert self.bytesLogFileTagsEvent.className == "BytesLogFileTagsEvent"
        assert self.bytesLogFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = BytesLogFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "bytesLogFileTagsEvent"
        assert defaultFileTagsEvent.event == "bytes log file tags event"
        assert defaultFileTagsEvent.classType == "BytesLogFileTagsEvent"
        assert defaultFileTagsEvent.className == "BytesLogFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(BytesLogFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTagsEvent.to_dict()
        createdEvent = BytesLogFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileTagsEvent.to_json()
        createdEvent = BytesLogFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileTagsEvent)
        assert createdEvent.id == self.bytesLogFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesLogFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesLogFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesLogFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileTagsEvent.to_bytes()
        createdEvent = BytesLogFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileTagsEvent)
        assert createdEvent.id == self.bytesLogFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesLogFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesLogFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesLogFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesLogFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.bytesLogFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.bytesLogFileTagsEvent.tagAction = "removed"
        assert self.bytesLogFileTagsEvent.tagAction == "removed"

        self.bytesLogFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileTagsEvent.tagAction = "updated"
        self.bytesLogFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.bytesLogFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.bytesLogFileTagsEvent.targetTag = "maintenance_mode"
        assert self.bytesLogFileTagsEvent.targetTag == "maintenance_mode"

        self.bytesLogFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileTagsEvent.targetTag = "blocked"
        self.bytesLogFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.bytesLogFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.bytesLogFileTagsEvent, "_tagAction", new=123):
            assert self.bytesLogFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.bytesLogFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.bytesLogFileTagsEvent, "_targetTag", new=123):
            assert self.bytesLogFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileTagsEvent.update(updateData) == True
        assert self.bytesLogFileTagsEvent.id == 99
        assert self.bytesLogFileTagsEvent.tagAction == "removed"
        assert self.bytesLogFileTagsEvent.targetTag == "obsolete_tag"
        assert self.bytesLogFileTagsEvent.targetId == 88

        assert self.bytesLogFileTagsEvent.update(False) == False
        assert self.bytesLogFileTagsEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileTagsEvent._readOnly = True
        assert self.bytesLogFileTagsEvent.update(updateData) == False
        self.bytesLogFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileTagsEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.bytesLogFileTagsEvent.from_dict(data) == True
        assert self.bytesLogFileTagsEvent.tagAction == "updated"
        assert self.bytesLogFileTagsEvent.targetTag == "new_tag"

        assert self.bytesLogFileTagsEvent.from_dict(False) == False
        assert self.bytesLogFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileTagsEvent._readOnly = True
        assert self.bytesLogFileTagsEvent.from_dict(data) == False
        self.bytesLogFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileTagsEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileTagsEvent.set_target_from_file, self.bytesLogFileTagsEvent.set_target_from_instance):
            self.bytesLogFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsEvent.targetId == 55
            assert self.bytesLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileTagsEvent.targetClassId == 12
            assert self.bytesLogFileTagsEvent.targetClassCode == 0x120
            assert self.bytesLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileTagsEvent.targetId == 55
            assert self.bytesLogFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileTagsEvent.lock()
        assert self.bytesLogFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileTagsEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileTagsEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileTagsEvent.targetFileName == "updated.log"
        assert self.bytesLogFileTagsEvent.targetFileSize == 88
        assert self.bytesLogFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileTagsEvent.targetId == 43
        assert self.bytesLogFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileTagsEvent, attrName, new=badValue):
                assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False
                assert self.bytesLogFileTagsEvent.to_dict() == {}
                assert str(self.bytesLogFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileTagsEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="bytes log file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of bytes log file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file tags event_identity",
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
                BytesLogFileTagsEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileTagsEvent.__init_from_json__(instance.to_json()),
                BytesLogFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileTagsEvent, FileEvent)
        assert isinstance(self.bytesLogFileTagsEvent, FileTagsEvent)
        assert isinstance(self.bytesLogFileTagsEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileTagsEvent, BytesFileTagsEvent)
        assert isinstance(self.bytesLogFileTagsEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileTagsEvent, LogFileTagsEvent)
        assert isinstance(self.bytesLogFileTagsEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTagsEvent.set_target_from_file, self.bytesLogFileTagsEvent.set_target_from_instance):
            self.bytesLogFileTagsEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileTagsEvent.targetBytesFormat == "png"
            assert self.bytesLogFileTagsEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagsEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileTagsEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileTagsEvent, attrName, newValue)
            assert getattr(self.bytesLogFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagsEvent, attrName, badValue)

            assert getattr(self.bytesLogFileTagsEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileTagsEvent, attrName)
            assert getattr(self.bytesLogFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False
            assert self.bytesLogFileTagsEvent.to_dict() == {}
            assert str(self.bytesLogFileTagsEvent) == "class not conform"

            setattr(self.bytesLogFileTagsEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileTagsEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileTagsEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagsEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTagsEvent.set_target_from_file, self.bytesLogFileTagsEvent.set_target_from_instance):
            self.bytesLogFileTagsEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsEvent.targetLogIsValid == True
            assert self.bytesLogFileTagsEvent.targetLogEntryCount == 2
            assert self.bytesLogFileTagsEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileTagsEvent.targetLogIsValid == False
            assert self.bytesLogFileTagsEvent.targetLogEntryCount == 2
            assert self.bytesLogFileTagsEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagsEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileTagsEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileTagsEvent, attrName, newValue)
            assert getattr(self.bytesLogFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagsEvent, attrName, badValue)

            assert getattr(self.bytesLogFileTagsEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileTagsEvent, attrName)
            assert getattr(self.bytesLogFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False
            assert self.bytesLogFileTagsEvent.to_dict() == {}
            assert str(self.bytesLogFileTagsEvent) == "class not conform"

            setattr(self.bytesLogFileTagsEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileTagsEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileTagsEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagsEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileTagsEvent.to_dict()
        checksum = self.bytesLogFileTagsEvent.checksum

        assert self.bytesLogFileTagsEvent.update("not_a_dict") == False
        assert self.bytesLogFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileTagsEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileTagsEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagsEvent.checksum == checksum

        with mock.patch.object(BytesFileTagsEvent, "to_dict", return_value=False):
            assert self.bytesLogFileTagsEvent.to_dict() == {}
        with mock.patch.object(BytesFileTagsEvent, "from_dict", return_value=False):
            assert self.bytesLogFileTagsEvent.from_dict(data) == False
        with mock.patch.object(BytesFileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileTagsEvent.check_attributes_conformity() == False

        self.bytesLogFileTagsEvent.lock()
        assert self.bytesLogFileTagsEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagsEvent.from_dict(data) == False