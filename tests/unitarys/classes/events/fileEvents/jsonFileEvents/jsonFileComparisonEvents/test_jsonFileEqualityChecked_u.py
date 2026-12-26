"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileEqualityChecked import *

class Test_jsonFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the JsonFileEqualityChecked

            attribute:
                jsonFileEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.jsonFileEqualityChecked = JsonFileEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="jsonFileComparisonEvent",
            event="json file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileEqualityChecked, JsonFileEqualityChecked)
        assert isinstance(self.jsonFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.jsonFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.jsonFileEqualityChecked, JsonFileEvent)
        assert isinstance(self.jsonFileEqualityChecked, ClassEvent)
        assert isinstance(self.jsonFileEqualityChecked, Event)
        assert isinstance(self.jsonFileEqualityChecked, MainClass)
        assert isinstance(self.jsonFileEqualityChecked, Exception)

        assert self.jsonFileEqualityChecked.id == 1
        assert self.jsonFileEqualityChecked.isEqual == False
        assert self.jsonFileEqualityChecked.comparedId == 99
        assert self.jsonFileEqualityChecked.targetFilePath == "data/report.json"
        assert self.jsonFileEqualityChecked.targetFileName == "report.json"
        assert self.jsonFileEqualityChecked.targetFileSize == 100
        assert self.jsonFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileEqualityChecked.targetId == 42
        assert self.jsonFileEqualityChecked.eventType == "jsonFileComparisonEvent"
        assert self.jsonFileEqualityChecked.classType == "JsonFileEqualityChecked"
        assert self.jsonFileEqualityChecked.className == "JsonFileEqualityChecked"
        assert self.jsonFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileComparisonEvent"
        assert defaultEvt.event == "json file equality checked"
        assert defaultEvt.classType == "JsonFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileEqualityChecked.to_dict()
        createdEvent = JsonFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileEqualityChecked.to_json()
        createdEvent = JsonFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileEqualityChecked)
        assert createdEvent.isEqual == self.jsonFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.jsonFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileEqualityChecked.to_bytes()
        createdEvent = JsonFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileEqualityChecked)
        assert createdEvent.isEqual == self.jsonFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.jsonFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.jsonFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.jsonFileEqualityChecked.isEqual = True
        assert self.jsonFileEqualityChecked.isEqual == True

        self.jsonFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileEqualityChecked.isEqual = False
        self.jsonFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.jsonFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.jsonFileEqualityChecked, "_isEqual", new="bad"):
            assert self.jsonFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.jsonFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.jsonFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = JsonFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = JsonFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.jsonFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.jsonFileEqualityChecked.targetId == 10
        assert self.jsonFileEqualityChecked.comparedId == 20
        assert self.jsonFileEqualityChecked.isEqual == False

        assert self.jsonFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.jsonFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.jsonFileEqualityChecked._readOnly = True
        assert self.jsonFileEqualityChecked.check_equality(inst1, inst2) == False
        self.jsonFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileEqualityChecked.update(updateData) == True
        assert self.jsonFileEqualityChecked.id == 99
        assert self.jsonFileEqualityChecked.isEqual == True
        assert self.jsonFileEqualityChecked.comparedId == 88

        assert self.jsonFileEqualityChecked.update(False) == False
        assert self.jsonFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.jsonFileEqualityChecked._readOnly = True
        assert self.jsonFileEqualityChecked.update(updateData) == False
        self.jsonFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.jsonFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.jsonFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.jsonFileEqualityChecked.from_dict(data) == True
        assert self.jsonFileEqualityChecked.isEqual == True

        assert self.jsonFileEqualityChecked.from_dict(False) == False
        assert self.jsonFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.jsonFileEqualityChecked._readOnly = True
        assert self.jsonFileEqualityChecked.from_dict(data) == False
        self.jsonFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.jsonFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.jsonFileEqualityChecked) == "class not conform"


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

        for setTarget in (self.jsonFileEqualityChecked.set_target_from_file, self.jsonFileEqualityChecked.set_target_from_instance):
            self.jsonFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileEqualityChecked.targetId == 55
            assert self.jsonFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileEqualityChecked.targetClassName == "CustomFile"
            assert self.jsonFileEqualityChecked.targetClassId == 12
            assert self.jsonFileEqualityChecked.targetClassCode == 0x120
            assert self.jsonFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.jsonFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileEqualityChecked.targetId == 55
            assert self.jsonFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.jsonFileEqualityChecked.lock()
        assert self.jsonFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileEqualityChecked.update({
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
        assert self.jsonFileEqualityChecked.targetFilePath == "data/updated.json"
        assert self.jsonFileEqualityChecked.targetFileName == "updated.json"
        assert self.jsonFileEqualityChecked.targetFileSize == 88
        assert self.jsonFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileEqualityChecked.targetId == 43
        assert self.jsonFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonFileEqualityChecked.checksum

        assert self.jsonFileEqualityChecked.check_equality(JsonFile(id=9), MainClass(id=9)) == False
        assert self.jsonFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="json file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of json file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file equality checked event_identity",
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
                JsonFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                JsonFileEqualityChecked.__init_from_json__(instance.to_json()),
                JsonFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileEqualityChecked, FileEvent)
        assert isinstance(self.jsonFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.jsonFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.jsonFileEqualityChecked, JsonFileEvent)
        assert isinstance(self.jsonFileEqualityChecked, JsonFileComparisonEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileEqualityChecked.set_target_from_file, self.jsonFileEqualityChecked.set_target_from_instance):
            self.jsonFileEqualityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileEqualityChecked.targetJsonIsValid == True
            assert self.jsonFileEqualityChecked.targetJsonRootType == "object"
            assert self.jsonFileEqualityChecked.targetJsonLength == 2

            checksum = self.jsonFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileEqualityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileEqualityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileEqualityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileEqualityChecked, attrName, newValue)
            assert getattr(self.jsonFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileEqualityChecked, attrName, badValue)

            assert getattr(self.jsonFileEqualityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileEqualityChecked, attrName)
            assert getattr(self.jsonFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonFileEqualityChecked.check_attributes_conformity() == False
            assert self.jsonFileEqualityChecked.to_dict() == {}
            assert str(self.jsonFileEqualityChecked) == "class not conform"

            setattr(self.jsonFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.jsonFileEqualityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileEqualityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileEqualityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileEqualityChecked
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileEqualityChecked.to_dict()
        checksum = self.jsonFileEqualityChecked.checksum

        assert self.jsonFileEqualityChecked.update("not_a_dict") == False
        assert self.jsonFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.jsonFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.jsonFileEqualityChecked.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileEqualityChecked.checksum == checksum

        with mock.patch.object(FileEqualityChecked, "to_dict", return_value=False):
            assert self.jsonFileEqualityChecked.to_dict() == {}
        with mock.patch.object(FileEqualityChecked, "from_dict", return_value=False):
            assert self.jsonFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(FileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonFileEqualityChecked.check_attributes_conformity() == False

        self.jsonFileEqualityChecked.lock()
        assert self.jsonFileEqualityChecked.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.jsonFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), JsonFile(id=2)), (JsonFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.jsonFileEqualityChecked.check_equality(primary, compared) == False

        assert self.jsonFileEqualityChecked.checksum == checksum
        assert self.jsonFileEqualityChecked.check_equality(JsonFile(id=1), JsonFile(id=2)) == True
        self.jsonFileEqualityChecked.lock()
        assert self.jsonFileEqualityChecked.check_equality(JsonFile(id=1), JsonFile(id=2)) == False
