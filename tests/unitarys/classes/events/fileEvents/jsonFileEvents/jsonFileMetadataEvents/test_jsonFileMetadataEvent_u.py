"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileMetadataEvent import *

class Test_jsonFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileMetadataEvent

            attribute:
                jsonFileMetadataEvent: class to test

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
        self.jsonFileMetadataEvent = JsonFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileMetadataEvent",
            event="json file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileMetadataEvent",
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
        assert isinstance(self.jsonFileMetadataEvent, JsonFileMetadataEvent)
        assert isinstance(self.jsonFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.jsonFileMetadataEvent, JsonFileEvent)
        assert isinstance(self.jsonFileMetadataEvent, ClassEvent)
        assert isinstance(self.jsonFileMetadataEvent, Event)
        assert isinstance(self.jsonFileMetadataEvent, MainClass)
        assert isinstance(self.jsonFileMetadataEvent, Exception)

        assert self.jsonFileMetadataEvent.id == 1
        assert self.jsonFileMetadataEvent.metadataField == "extraData"
        assert self.jsonFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.jsonFileMetadataEvent.targetFilePath == "data/report.json"
        assert self.jsonFileMetadataEvent.targetFileName == "report.json"
        assert self.jsonFileMetadataEvent.targetFileSize == 100
        assert self.jsonFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileMetadataEvent.targetId == 42
        assert self.jsonFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileMetadataEvent.eventType == "jsonFileMetadataEvent"
        assert self.jsonFileMetadataEvent.classType == "JsonFileMetadataEvent"
        assert self.jsonFileMetadataEvent.className == "JsonFileMetadataEvent"
        assert self.jsonFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileMetadataEvent"
        assert defaultEvent.event == "json file metadata event"
        assert defaultEvent.classType == "JsonFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileMetadataEvent.to_dict()
        createdEvent = JsonFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileMetadataEvent.to_json()
        createdEvent = JsonFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileMetadataEvent.to_bytes()
        createdEvent = JsonFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.jsonFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.jsonFileMetadataEvent.metadataField = "description"
        assert self.jsonFileMetadataEvent.metadataField == "description"

        self.jsonFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileMetadataEvent.metadataField = "blocked"
        self.jsonFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.jsonFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.jsonFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.jsonFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.jsonFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileMetadataEvent.modifiedKeys = ["blocked"]
        self.jsonFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.jsonFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.jsonFileMetadataEvent, "_metadataField", new=123):
            assert self.jsonFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.jsonFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.jsonFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.jsonFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileMetadataEvent.update(updateData) == True
        assert self.jsonFileMetadataEvent.id == 99
        assert self.jsonFileMetadataEvent.metadataField == "sourceName"
        assert self.jsonFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.jsonFileMetadataEvent.targetId == 88

        assert self.jsonFileMetadataEvent.update(False) == False
        assert self.jsonFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.jsonFileMetadataEvent._readOnly = True
        assert self.jsonFileMetadataEvent.update(updateData) == False
        self.jsonFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.jsonFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.jsonFileMetadataEvent.from_dict(data) == True
        assert self.jsonFileMetadataEvent.metadataField == "description"
        assert self.jsonFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.jsonFileMetadataEvent.from_dict(False) == False
        assert self.jsonFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileMetadataEvent._readOnly = True
        assert self.jsonFileMetadataEvent.from_dict(data) == False
        self.jsonFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileMetadataEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileMetadataEvent.set_target_from_file, self.jsonFileMetadataEvent.set_target_from_instance):
            self.jsonFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMetadataEvent.targetId == 55
            assert self.jsonFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMetadataEvent.targetClassName == "CustomFile"
            assert self.jsonFileMetadataEvent.targetClassId == 12
            assert self.jsonFileMetadataEvent.targetClassCode == 0x120
            assert self.jsonFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileMetadataEvent.targetId == 55
            assert self.jsonFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileMetadataEvent.lock()
        assert self.jsonFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileMetadataEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileMetadataEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileMetadataEvent.targetFileName == "updated.json"
        assert self.jsonFileMetadataEvent.targetFileSize == 88
        assert self.jsonFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileMetadataEvent.targetId == 43
        assert self.jsonFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileMetadataEvent, attrName, new=badValue):
                assert self.jsonFileMetadataEvent.check_attributes_conformity() == False
                assert self.jsonFileMetadataEvent.to_dict() == {}
                assert str(self.jsonFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileMetadataEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of json file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file metadata event_identity",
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
                JsonFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                JsonFileMetadataEvent.__init_from_json__(instance.to_json()),
                JsonFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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
        instance = JsonFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileMetadataEvent, FileEvent)
        assert isinstance(self.jsonFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.jsonFileMetadataEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileMetadataEvent.set_target_from_file, self.jsonFileMetadataEvent.set_target_from_instance):
            self.jsonFileMetadataEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileMetadataEvent.targetJsonIsValid == True
            assert self.jsonFileMetadataEvent.targetJsonRootType == "object"
            assert self.jsonFileMetadataEvent.targetJsonLength == 2

            checksum = self.jsonFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileMetadataEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileMetadataEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileMetadataEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileMetadataEvent, attrName, newValue)
            assert getattr(self.jsonFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileMetadataEvent, attrName, badValue)

            assert getattr(self.jsonFileMetadataEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileMetadataEvent, attrName)
            assert getattr(self.jsonFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == False
            assert self.jsonFileMetadataEvent.to_dict() == {}
            assert str(self.jsonFileMetadataEvent) == "class not conform"

            setattr(self.jsonFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileMetadataEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileMetadataEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileMetadataEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileMetadataEvent.to_dict()
        checksum = self.jsonFileMetadataEvent.checksum

        assert self.jsonFileMetadataEvent.update("not_a_dict") == False
        assert self.jsonFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.jsonFileMetadataEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileMetadataEvent.checksum == checksum

        with mock.patch.object(FileMetadataEvent, "to_dict", return_value=False):
            assert self.jsonFileMetadataEvent.to_dict() == {}
        with mock.patch.object(FileMetadataEvent, "from_dict", return_value=False):
            assert self.jsonFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(FileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileMetadataEvent.check_attributes_conformity() == False

        self.jsonFileMetadataEvent.lock()
        assert self.jsonFileMetadataEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileMetadataEvent.from_dict(data) == False
