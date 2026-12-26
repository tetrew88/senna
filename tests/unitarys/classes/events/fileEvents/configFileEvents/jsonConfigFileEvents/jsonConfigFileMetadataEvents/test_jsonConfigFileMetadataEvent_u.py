"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileMetadataEvent import *

class Test_jsonConfigFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileMetadataEvent

            attribute:
                jsonConfigFileMetadataEvent: class to test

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
        self.jsonConfigFileMetadataEvent = JsonConfigFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileMetadataEvent",
            event="json config file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileMetadataEvent",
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
        assert isinstance(self.jsonConfigFileMetadataEvent, JsonConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, Event)
        assert isinstance(self.jsonConfigFileMetadataEvent, MainClass)
        assert isinstance(self.jsonConfigFileMetadataEvent, Exception)

        assert self.jsonConfigFileMetadataEvent.id == 1
        assert self.jsonConfigFileMetadataEvent.metadataField == "extraData"
        assert self.jsonConfigFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.jsonConfigFileMetadataEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileMetadataEvent.targetFileName == "report.json"
        assert self.jsonConfigFileMetadataEvent.targetFileSize == 100
        assert self.jsonConfigFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileMetadataEvent.targetId == 42
        assert self.jsonConfigFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileMetadataEvent.eventType == "jsonConfigFileMetadataEvent"
        assert self.jsonConfigFileMetadataEvent.classType == "JsonConfigFileMetadataEvent"
        assert self.jsonConfigFileMetadataEvent.className == "JsonConfigFileMetadataEvent"
        assert self.jsonConfigFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileMetadataEvent"
        assert defaultEvent.event == "json config file metadata event"
        assert defaultEvent.classType == "JsonConfigFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileMetadataEvent.to_dict()
        createdEvent = JsonConfigFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileMetadataEvent.to_json()
        createdEvent = JsonConfigFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonConfigFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileMetadataEvent.to_bytes()
        createdEvent = JsonConfigFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonConfigFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.jsonConfigFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.jsonConfigFileMetadataEvent.metadataField = "description"
        assert self.jsonConfigFileMetadataEvent.metadataField == "description"

        self.jsonConfigFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileMetadataEvent.metadataField = "blocked"
        self.jsonConfigFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.jsonConfigFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.jsonConfigFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.jsonConfigFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.jsonConfigFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileMetadataEvent.modifiedKeys = ["blocked"]
        self.jsonConfigFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.jsonConfigFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.jsonConfigFileMetadataEvent, "_metadataField", new=123):
            assert self.jsonConfigFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.jsonConfigFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.jsonConfigFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.jsonConfigFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileMetadataEvent.update(updateData) == True
        assert self.jsonConfigFileMetadataEvent.id == 99
        assert self.jsonConfigFileMetadataEvent.metadataField == "sourceName"
        assert self.jsonConfigFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.jsonConfigFileMetadataEvent.targetId == 88

        assert self.jsonConfigFileMetadataEvent.update(False) == False
        assert self.jsonConfigFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileMetadataEvent._readOnly = True
        assert self.jsonConfigFileMetadataEvent.update(updateData) == False
        self.jsonConfigFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.jsonConfigFileMetadataEvent.from_dict(data) == True
        assert self.jsonConfigFileMetadataEvent.metadataField == "description"
        assert self.jsonConfigFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.jsonConfigFileMetadataEvent.from_dict(False) == False
        assert self.jsonConfigFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileMetadataEvent._readOnly = True
        assert self.jsonConfigFileMetadataEvent.from_dict(data) == False
        self.jsonConfigFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileMetadataEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileMetadataEvent.set_target_from_file, self.jsonConfigFileMetadataEvent.set_target_from_instance):
            self.jsonConfigFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMetadataEvent.targetId == 55
            assert self.jsonConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMetadataEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileMetadataEvent.targetClassId == 12
            assert self.jsonConfigFileMetadataEvent.targetClassCode == 0x120
            assert self.jsonConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileMetadataEvent.targetId == 55
            assert self.jsonConfigFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileMetadataEvent.lock()
        assert self.jsonConfigFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileMetadataEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileMetadataEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileMetadataEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileMetadataEvent.targetFileSize == 88
        assert self.jsonConfigFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileMetadataEvent.targetId == 43
        assert self.jsonConfigFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileMetadataEvent, attrName, new=badValue):
                assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileMetadataEvent.to_dict() == {}
                assert str(self.jsonConfigFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileMetadataEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json config file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of json config file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file metadata event_identity",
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
                JsonConfigFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileMetadataEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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
        instance = JsonConfigFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFileMetadataEvent, FileEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, JsonFileMetadataEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, ConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFileMetadataEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileMetadataEvent.set_target_from_file, self.jsonConfigFileMetadataEvent.set_target_from_instance):
            self.jsonConfigFileMetadataEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMetadataEvent.targetJsonIsValid == True
            assert self.jsonConfigFileMetadataEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileMetadataEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileMetadataEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileMetadataEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileMetadataEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileMetadataEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileMetadataEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileMetadataEvent, attrName)
            assert getattr(self.jsonConfigFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileMetadataEvent.to_dict() == {}
            assert str(self.jsonConfigFileMetadataEvent) == "class not conform"

            setattr(self.jsonConfigFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileMetadataEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileMetadataEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileMetadataEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileMetadataEvent.set_target_from_file, self.jsonConfigFileMetadataEvent.set_target_from_instance):
            self.jsonConfigFileMetadataEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMetadataEvent.targetConfigIsValid == True
            assert self.jsonConfigFileMetadataEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileMetadataEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileMetadataEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileMetadataEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMetadataEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileMetadataEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileMetadataEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileMetadataEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileMetadataEvent, attrName)
            assert getattr(self.jsonConfigFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileMetadataEvent.to_dict() == {}
            assert str(self.jsonConfigFileMetadataEvent) == "class not conform"

            setattr(self.jsonConfigFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileMetadataEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileMetadataEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileMetadataEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileMetadataEvent.to_dict()
        checksum = self.jsonConfigFileMetadataEvent.checksum

        assert self.jsonConfigFileMetadataEvent.update("not_a_dict") == False
        assert self.jsonConfigFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileMetadataEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileMetadataEvent.checksum == checksum

        with mock.patch.object(JsonFileMetadataEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileMetadataEvent.to_dict() == {}
        with mock.patch.object(JsonFileMetadataEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(JsonFileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileMetadataEvent.check_attributes_conformity() == False

        self.jsonConfigFileMetadataEvent.lock()
        assert self.jsonConfigFileMetadataEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileMetadataEvent.from_dict(data) == False