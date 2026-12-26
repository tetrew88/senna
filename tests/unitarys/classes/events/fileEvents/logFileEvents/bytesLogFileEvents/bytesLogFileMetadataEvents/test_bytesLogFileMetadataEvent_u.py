"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileMetadataEvent import *

class Test_bytesLogFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileMetadataEvent

            attribute:
                bytesLogFileMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.bytesLogFileMetadataEvent = BytesLogFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="bytesLogFileMetadataEvent",
            event="bytes log file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileMetadataEvent, BytesLogFileMetadataEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, ClassEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, Event)
        assert isinstance(self.bytesLogFileMetadataEvent, MainClass)
        assert isinstance(self.bytesLogFileMetadataEvent, Exception)

        assert self.bytesLogFileMetadataEvent.id == 1
        assert self.bytesLogFileMetadataEvent.metadataField == "extraData"
        assert self.bytesLogFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.bytesLogFileMetadataEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileMetadataEvent.targetFileName == "report.log"
        assert self.bytesLogFileMetadataEvent.targetFileSize == 100
        assert self.bytesLogFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileMetadataEvent.targetId == 42
        assert self.bytesLogFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileMetadataEvent.eventType == "bytesLogFileMetadataEvent"
        assert self.bytesLogFileMetadataEvent.classType == "BytesLogFileMetadataEvent"
        assert self.bytesLogFileMetadataEvent.className == "BytesLogFileMetadataEvent"
        assert self.bytesLogFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileMetadataEvent"
        assert defaultEvent.event == "bytes log file metadata event"
        assert defaultEvent.classType == "BytesLogFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileMetadataEvent.to_dict()
        createdEvent = BytesLogFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileMetadataEvent.to_json()
        createdEvent = BytesLogFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesLogFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesLogFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileMetadataEvent.to_bytes()
        createdEvent = BytesLogFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesLogFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesLogFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.bytesLogFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.bytesLogFileMetadataEvent.metadataField = "description"
        assert self.bytesLogFileMetadataEvent.metadataField == "description"

        self.bytesLogFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileMetadataEvent.metadataField = "blocked"
        self.bytesLogFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.bytesLogFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.bytesLogFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.bytesLogFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.bytesLogFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileMetadataEvent.modifiedKeys = ["blocked"]
        self.bytesLogFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.bytesLogFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.bytesLogFileMetadataEvent, "_metadataField", new=123):
            assert self.bytesLogFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.bytesLogFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.bytesLogFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.bytesLogFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileMetadataEvent.update(updateData) == True
        assert self.bytesLogFileMetadataEvent.id == 99
        assert self.bytesLogFileMetadataEvent.metadataField == "sourceName"
        assert self.bytesLogFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.bytesLogFileMetadataEvent.targetId == 88

        assert self.bytesLogFileMetadataEvent.update(False) == False
        assert self.bytesLogFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileMetadataEvent._readOnly = True
        assert self.bytesLogFileMetadataEvent.update(updateData) == False
        self.bytesLogFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.bytesLogFileMetadataEvent.from_dict(data) == True
        assert self.bytesLogFileMetadataEvent.metadataField == "description"
        assert self.bytesLogFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.bytesLogFileMetadataEvent.from_dict(False) == False
        assert self.bytesLogFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileMetadataEvent._readOnly = True
        assert self.bytesLogFileMetadataEvent.from_dict(data) == False
        self.bytesLogFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileMetadataEvent) == "class not conform"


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

        for setTarget in (self.bytesLogFileMetadataEvent.set_target_from_file, self.bytesLogFileMetadataEvent.set_target_from_instance):
            self.bytesLogFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMetadataEvent.targetId == 55
            assert self.bytesLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMetadataEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileMetadataEvent.targetClassId == 12
            assert self.bytesLogFileMetadataEvent.targetClassCode == 0x120
            assert self.bytesLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileMetadataEvent.targetId == 55
            assert self.bytesLogFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileMetadataEvent.lock()
        assert self.bytesLogFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileMetadataEvent.update({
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
        assert self.bytesLogFileMetadataEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileMetadataEvent.targetFileName == "updated.log"
        assert self.bytesLogFileMetadataEvent.targetFileSize == 88
        assert self.bytesLogFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileMetadataEvent.targetId == 43
        assert self.bytesLogFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileMetadataEvent, attrName, new=badValue):
                assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False
                assert self.bytesLogFileMetadataEvent.to_dict() == {}
                assert str(self.bytesLogFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileMetadataEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="bytes log file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of bytes log file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file metadata event_identity",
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
                BytesLogFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileMetadataEvent.__init_from_json__(instance.to_json()),
                BytesLogFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = BytesLogFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileMetadataEvent, FileEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, BytesFileMetadataEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, LogFileMetadataEvent)
        assert isinstance(self.bytesLogFileMetadataEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileMetadataEvent.set_target_from_file, self.bytesLogFileMetadataEvent.set_target_from_instance):
            self.bytesLogFileMetadataEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMetadataEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileMetadataEvent.targetBytesFormat == "png"
            assert self.bytesLogFileMetadataEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileMetadataEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileMetadataEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileMetadataEvent, attrName, newValue)
            assert getattr(self.bytesLogFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileMetadataEvent, attrName, badValue)

            assert getattr(self.bytesLogFileMetadataEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileMetadataEvent, attrName)
            assert getattr(self.bytesLogFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False
            assert self.bytesLogFileMetadataEvent.to_dict() == {}
            assert str(self.bytesLogFileMetadataEvent) == "class not conform"

            setattr(self.bytesLogFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileMetadataEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileMetadataEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileMetadataEvent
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

        for setTarget in (self.bytesLogFileMetadataEvent.set_target_from_file, self.bytesLogFileMetadataEvent.set_target_from_instance):
            self.bytesLogFileMetadataEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileMetadataEvent.targetLogIsValid == True
            assert self.bytesLogFileMetadataEvent.targetLogEntryCount == 2
            assert self.bytesLogFileMetadataEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileMetadataEvent.targetLogIsValid == False
            assert self.bytesLogFileMetadataEvent.targetLogEntryCount == 2
            assert self.bytesLogFileMetadataEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileMetadataEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileMetadataEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileMetadataEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileMetadataEvent, attrName, newValue)
            assert getattr(self.bytesLogFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileMetadataEvent, attrName, badValue)

            assert getattr(self.bytesLogFileMetadataEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileMetadataEvent, attrName)
            assert getattr(self.bytesLogFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False
            assert self.bytesLogFileMetadataEvent.to_dict() == {}
            assert str(self.bytesLogFileMetadataEvent) == "class not conform"

            setattr(self.bytesLogFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileMetadataEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileMetadataEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileMetadataEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileMetadataEvent.to_dict()
        checksum = self.bytesLogFileMetadataEvent.checksum

        assert self.bytesLogFileMetadataEvent.update("not_a_dict") == False
        assert self.bytesLogFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileMetadataEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileMetadataEvent.checksum == checksum

        with mock.patch.object(BytesFileMetadataEvent, "to_dict", return_value=False):
            assert self.bytesLogFileMetadataEvent.to_dict() == {}
        with mock.patch.object(BytesFileMetadataEvent, "from_dict", return_value=False):
            assert self.bytesLogFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(BytesFileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileMetadataEvent.check_attributes_conformity() == False

        self.bytesLogFileMetadataEvent.lock()
        assert self.bytesLogFileMetadataEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileMetadataEvent.from_dict(data) == False