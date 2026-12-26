"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileMetadataEvent import *

class Test_bytesConfigFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileMetadataEvent

            attribute:
                bytesConfigFileMetadataEvent: class to test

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
        self.bytesConfigFileMetadataEvent = BytesConfigFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileMetadataEvent",
            event="bytes config file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileMetadataEvent",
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
        assert isinstance(self.bytesConfigFileMetadataEvent, BytesConfigFileMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, Event)
        assert isinstance(self.bytesConfigFileMetadataEvent, MainClass)
        assert isinstance(self.bytesConfigFileMetadataEvent, Exception)

        assert self.bytesConfigFileMetadataEvent.id == 1
        assert self.bytesConfigFileMetadataEvent.metadataField == "extraData"
        assert self.bytesConfigFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.bytesConfigFileMetadataEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileMetadataEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileMetadataEvent.targetFileSize == 100
        assert self.bytesConfigFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileMetadataEvent.targetId == 42
        assert self.bytesConfigFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileMetadataEvent.eventType == "bytesConfigFileMetadataEvent"
        assert self.bytesConfigFileMetadataEvent.classType == "BytesConfigFileMetadataEvent"
        assert self.bytesConfigFileMetadataEvent.className == "BytesConfigFileMetadataEvent"
        assert self.bytesConfigFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileMetadataEvent"
        assert defaultEvent.event == "bytes config file metadata event"
        assert defaultEvent.classType == "BytesConfigFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileMetadataEvent.to_dict()
        createdEvent = BytesConfigFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileMetadataEvent.to_json()
        createdEvent = BytesConfigFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesConfigFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesConfigFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileMetadataEvent.to_bytes()
        createdEvent = BytesConfigFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesConfigFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesConfigFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.bytesConfigFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.bytesConfigFileMetadataEvent.metadataField = "description"
        assert self.bytesConfigFileMetadataEvent.metadataField == "description"

        self.bytesConfigFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileMetadataEvent.metadataField = "blocked"
        self.bytesConfigFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.bytesConfigFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.bytesConfigFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.bytesConfigFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.bytesConfigFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileMetadataEvent.modifiedKeys = ["blocked"]
        self.bytesConfigFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.bytesConfigFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.bytesConfigFileMetadataEvent, "_metadataField", new=123):
            assert self.bytesConfigFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.bytesConfigFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.bytesConfigFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.bytesConfigFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileMetadataEvent.update(updateData) == True
        assert self.bytesConfigFileMetadataEvent.id == 99
        assert self.bytesConfigFileMetadataEvent.metadataField == "sourceName"
        assert self.bytesConfigFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.bytesConfigFileMetadataEvent.targetId == 88

        assert self.bytesConfigFileMetadataEvent.update(False) == False
        assert self.bytesConfigFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileMetadataEvent._readOnly = True
        assert self.bytesConfigFileMetadataEvent.update(updateData) == False
        self.bytesConfigFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.bytesConfigFileMetadataEvent.from_dict(data) == True
        assert self.bytesConfigFileMetadataEvent.metadataField == "description"
        assert self.bytesConfigFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.bytesConfigFileMetadataEvent.from_dict(False) == False
        assert self.bytesConfigFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileMetadataEvent._readOnly = True
        assert self.bytesConfigFileMetadataEvent.from_dict(data) == False
        self.bytesConfigFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileMetadataEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileMetadataEvent.set_target_from_file, self.bytesConfigFileMetadataEvent.set_target_from_instance):
            self.bytesConfigFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataEvent.targetId == 55
            assert self.bytesConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileMetadataEvent.targetClassId == 12
            assert self.bytesConfigFileMetadataEvent.targetClassCode == 0x120
            assert self.bytesConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileMetadataEvent.targetId == 55
            assert self.bytesConfigFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileMetadataEvent.lock()
        assert self.bytesConfigFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileMetadataEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileMetadataEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileMetadataEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileMetadataEvent.targetFileSize == 88
        assert self.bytesConfigFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileMetadataEvent.targetId == 43
        assert self.bytesConfigFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileMetadataEvent, attrName, new=badValue):
                assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileMetadataEvent.to_dict() == {}
                assert str(self.bytesConfigFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileMetadataEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of bytes config file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file metadata event_identity",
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
                BytesConfigFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileMetadataEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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
        instance = BytesConfigFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileMetadataEvent, FileEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, BytesFileMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, ConfigFileMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileMetadataEvent.set_target_from_file, self.bytesConfigFileMetadataEvent.set_target_from_instance):
            self.bytesConfigFileMetadataEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileMetadataEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileMetadataEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileMetadataEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileMetadataEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileMetadataEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileMetadataEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileMetadataEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileMetadataEvent, attrName)
            assert getattr(self.bytesConfigFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileMetadataEvent.to_dict() == {}
            assert str(self.bytesConfigFileMetadataEvent) == "class not conform"

            setattr(self.bytesConfigFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileMetadataEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileMetadataEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileMetadataEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileMetadataEvent.set_target_from_file, self.bytesConfigFileMetadataEvent.set_target_from_instance):
            self.bytesConfigFileMetadataEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataEvent.targetConfigIsValid == True
            assert self.bytesConfigFileMetadataEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileMetadataEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileMetadataEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileMetadataEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileMetadataEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileMetadataEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileMetadataEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileMetadataEvent, attrName)
            assert getattr(self.bytesConfigFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileMetadataEvent.to_dict() == {}
            assert str(self.bytesConfigFileMetadataEvent) == "class not conform"

            setattr(self.bytesConfigFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileMetadataEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileMetadataEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileMetadataEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileMetadataEvent.to_dict()
        checksum = self.bytesConfigFileMetadataEvent.checksum

        assert self.bytesConfigFileMetadataEvent.update("not_a_dict") == False
        assert self.bytesConfigFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileMetadataEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileMetadataEvent.checksum == checksum

        with mock.patch.object(BytesFileMetadataEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileMetadataEvent.to_dict() == {}
        with mock.patch.object(BytesFileMetadataEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(BytesFileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileMetadataEvent.check_attributes_conformity() == False

        self.bytesConfigFileMetadataEvent.lock()
        assert self.bytesConfigFileMetadataEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileMetadataEvent.from_dict(data) == False