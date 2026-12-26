"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileDiffChecked import *

class Test_jsonFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the JsonFileDiffChecked

            attribute:
                jsonFileDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.jsonFileDiffChecked = JsonFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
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
            event="json file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileDiffChecked, JsonFileDiffChecked)
        assert isinstance(self.jsonFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.jsonFileDiffChecked, JsonFileEvent)
        assert isinstance(self.jsonFileDiffChecked, ClassEvent)
        assert isinstance(self.jsonFileDiffChecked, Event)
        assert isinstance(self.jsonFileDiffChecked, MainClass)
        assert isinstance(self.jsonFileDiffChecked, Exception)

        assert self.jsonFileDiffChecked.id == 1
        assert self.jsonFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.jsonFileDiffChecked.isEqual == False
        assert self.jsonFileDiffChecked.comparedId == 99
        assert self.jsonFileDiffChecked.targetFilePath == "data/report.json"
        assert self.jsonFileDiffChecked.targetFileName == "report.json"
        assert self.jsonFileDiffChecked.targetFileSize == 100
        assert self.jsonFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileDiffChecked.targetId == 42
        assert self.jsonFileDiffChecked.eventType == "jsonFileComparisonEvent"
        assert self.jsonFileDiffChecked.classType == "JsonFileDiffChecked"
        assert self.jsonFileDiffChecked.className == "JsonFileDiffChecked"
        assert self.jsonFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileComparisonEvent"
        assert defaultEvt.event == "json file diff checked"
        assert defaultEvt.classType == "JsonFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileDiffChecked):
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
            JsonFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            JsonFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            JsonFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileDiffChecked.to_dict()
        createdEvent = JsonFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileDiffChecked.to_json()
        createdEvent = JsonFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileDiffChecked)
        assert createdEvent.differences == self.jsonFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileDiffChecked.to_bytes()
        createdEvent = JsonFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileDiffChecked)
        assert createdEvent.differences == self.jsonFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.jsonFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.jsonFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.jsonFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.jsonFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileDiffChecked.differences = {}
        self.jsonFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.jsonFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.jsonFileDiffChecked.isEqual = True
        assert self.jsonFileDiffChecked.isEqual == True

        self.jsonFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileDiffChecked.isEqual = False
        self.jsonFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.jsonFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.jsonFileDiffChecked, "_differences", new="bad"):
            assert self.jsonFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.jsonFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.jsonFileDiffChecked, "_isEqual", new="bad"):
            assert self.jsonFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.jsonFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.jsonFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = JsonFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = JsonFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.jsonFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.jsonFileDiffChecked.targetId == 10
        assert self.jsonFileDiffChecked.comparedId == 20
        assert self.jsonFileDiffChecked.isEqual == False
        assert self.jsonFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.jsonFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.jsonFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.jsonFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.jsonFileDiffChecked._readOnly = True
        assert self.jsonFileDiffChecked.compare_instances(inst1, inst2) == False
        self.jsonFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileDiffChecked.update(updateData) == True
        assert self.jsonFileDiffChecked.id == 99
        assert self.jsonFileDiffChecked.differences == {}
        assert self.jsonFileDiffChecked.isEqual == True
        assert self.jsonFileDiffChecked.comparedId == 88

        assert self.jsonFileDiffChecked.update(False) == False
        assert self.jsonFileDiffChecked.update({"unknownOnly": 123}) == False

        self.jsonFileDiffChecked._readOnly = True
        assert self.jsonFileDiffChecked.update(updateData) == False
        self.jsonFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.jsonFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileDiffChecked, 'check_conformity', return_value=False):
            assert self.jsonFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.jsonFileDiffChecked.from_dict(data) == True
        assert self.jsonFileDiffChecked.differences == {}
        assert self.jsonFileDiffChecked.isEqual == True

        assert self.jsonFileDiffChecked.from_dict(False) == False
        assert self.jsonFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.jsonFileDiffChecked._readOnly = True
        assert self.jsonFileDiffChecked.from_dict(data) == False
        self.jsonFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.jsonFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.jsonFileDiffChecked) == "class not conform"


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

        for setTarget in (self.jsonFileDiffChecked.set_target_from_file, self.jsonFileDiffChecked.set_target_from_instance):
            self.jsonFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDiffChecked.targetId == 55
            assert self.jsonFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDiffChecked.targetClassName == "CustomFile"
            assert self.jsonFileDiffChecked.targetClassId == 12
            assert self.jsonFileDiffChecked.targetClassCode == 0x120
            assert self.jsonFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.jsonFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileDiffChecked.targetId == 55
            assert self.jsonFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.jsonFileDiffChecked.lock()
        assert self.jsonFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.jsonFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileDiffChecked.update({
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
        assert self.jsonFileDiffChecked.targetFilePath == "data/updated.json"
        assert self.jsonFileDiffChecked.targetFileName == "updated.json"
        assert self.jsonFileDiffChecked.targetFileSize == 88
        assert self.jsonFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileDiffChecked.targetId == 43
        assert self.jsonFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonFileDiffChecked.checksum

        assert self.jsonFileDiffChecked.compare_instances(JsonFile(id=9), MainClass(id=9)) == False
        assert self.jsonFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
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
            event="json file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of json file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file diff checked event_identity",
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
                JsonFileDiffChecked.__init_from_dict__(instance.to_dict()),
                JsonFileDiffChecked.__init_from_json__(instance.to_json()),
                JsonFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = JsonFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileDiffChecked, FileEvent)
        assert isinstance(self.jsonFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonFileDiffChecked, FileDiffChecked)
        assert isinstance(self.jsonFileDiffChecked, JsonFileEvent)
        assert isinstance(self.jsonFileDiffChecked, JsonFileComparisonEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileDiffChecked.set_target_from_file, self.jsonFileDiffChecked.set_target_from_instance):
            self.jsonFileDiffChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileDiffChecked.targetJsonIsValid == True
            assert self.jsonFileDiffChecked.targetJsonRootType == "object"
            assert self.jsonFileDiffChecked.targetJsonLength == 2

            checksum = self.jsonFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileDiffChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileDiffChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileDiffChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileDiffChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileDiffChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileDiffChecked, attrName, newValue)
            assert getattr(self.jsonFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileDiffChecked, attrName, badValue)

            assert getattr(self.jsonFileDiffChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileDiffChecked, attrName)
            assert getattr(self.jsonFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonFileDiffChecked.check_attributes_conformity() == False
            assert self.jsonFileDiffChecked.to_dict() == {}
            assert str(self.jsonFileDiffChecked) == "class not conform"

            setattr(self.jsonFileDiffChecked, f"_{attrName}", goodValue)
            assert self.jsonFileDiffChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileDiffChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileDiffChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileDiffChecked
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileDiffChecked.to_dict()
        checksum = self.jsonFileDiffChecked.checksum

        assert self.jsonFileDiffChecked.update("not_a_dict") == False
        assert self.jsonFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.jsonFileDiffChecked.from_dict("not_a_dict") == False
        assert self.jsonFileDiffChecked.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileDiffChecked.checksum == checksum

        with mock.patch.object(FileDiffChecked, "to_dict", return_value=False):
            assert self.jsonFileDiffChecked.to_dict() == {}
        with mock.patch.object(FileDiffChecked, "from_dict", return_value=False):
            assert self.jsonFileDiffChecked.from_dict(data) == False
        with mock.patch.object(FileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonFileDiffChecked.check_attributes_conformity() == False

        self.jsonFileDiffChecked.lock()
        assert self.jsonFileDiffChecked.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.jsonFileDiffChecked.checksum

        for primary, compared in [(File(id=1), JsonFile(id=2)), (JsonFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.jsonFileDiffChecked.compare_instances(primary, compared) == False

        assert self.jsonFileDiffChecked.checksum == checksum
        assert self.jsonFileDiffChecked.compare_instances(JsonFile(id=1), JsonFile(id=2)) == True
        self.jsonFileDiffChecked.lock()
        assert self.jsonFileDiffChecked.compare_instances(JsonFile(id=1), JsonFile(id=2)) == False
