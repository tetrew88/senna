"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileDiffChecked import *

class Test_fileDiffChecked_u(unittest.TestCase):
    """
        testing class of the FileDiffChecked

            attribute:
                fileDiffChecked: class to test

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
        self.fileDiffChecked = FileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="fileComparisonEvent",
            event="file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileDiffChecked",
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
        assert isinstance(self.fileDiffChecked, FileDiffChecked)
        assert isinstance(self.fileDiffChecked, FileComparisonEvent)
        assert isinstance(self.fileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.fileDiffChecked, FileEvent)
        assert isinstance(self.fileDiffChecked, ClassEvent)
        assert isinstance(self.fileDiffChecked, Event)
        assert isinstance(self.fileDiffChecked, MainClass)
        assert isinstance(self.fileDiffChecked, Exception)

        assert self.fileDiffChecked.id == 1
        assert self.fileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.fileDiffChecked.isEqual == False
        assert self.fileDiffChecked.comparedId == 99
        assert self.fileDiffChecked.targetFilePath == "data/report.txt"
        assert self.fileDiffChecked.targetFileName == "report.txt"
        assert self.fileDiffChecked.targetFileSize == 100
        assert self.fileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileDiffChecked.targetId == 42
        assert self.fileDiffChecked.eventType == "fileComparisonEvent"
        assert self.fileDiffChecked.classType == "FileDiffChecked"
        assert self.fileDiffChecked.className == "FileDiffChecked"
        assert self.fileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileComparisonEvent"
        assert defaultEvt.event == "file diff checked"
        assert defaultEvt.classType == "FileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileDiffChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            FileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            FileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileDiffChecked.to_dict()
        createdEvent = FileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileDiffChecked.to_json()
        createdEvent = FileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileDiffChecked)
        assert createdEvent.differences == self.fileDiffChecked.differences
        assert createdEvent.isEqual == self.fileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileDiffChecked.to_bytes()
        createdEvent = FileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileDiffChecked)
        assert createdEvent.differences == self.fileDiffChecked.differences
        assert createdEvent.isEqual == self.fileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.fileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.fileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.fileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.fileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileDiffChecked.differences = {}
        self.fileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.fileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.fileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.fileDiffChecked.isEqual = True
        assert self.fileDiffChecked.isEqual == True

        self.fileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileDiffChecked.isEqual = False
        self.fileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.fileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.fileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.fileDiffChecked, "_differences", new="bad"):
            assert self.fileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.fileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.fileDiffChecked, "_isEqual", new="bad"):
            assert self.fileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.fileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.fileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = File(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = File(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.fileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.fileDiffChecked.targetId == 10
        assert self.fileDiffChecked.comparedId == 20
        assert self.fileDiffChecked.isEqual == False
        assert self.fileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.fileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.fileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.fileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.fileDiffChecked._readOnly = True
        assert self.fileDiffChecked.compare_instances(inst1, inst2) == False
        self.fileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileDiffChecked.update(updateData) == True
        assert self.fileDiffChecked.id == 99
        assert self.fileDiffChecked.differences == {}
        assert self.fileDiffChecked.isEqual == True
        assert self.fileDiffChecked.comparedId == 88

        assert self.fileDiffChecked.update(False) == False
        assert self.fileDiffChecked.update({"unknownOnly": 123}) == False

        self.fileDiffChecked._readOnly = True
        assert self.fileDiffChecked.update(updateData) == False
        self.fileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.fileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileDiffChecked, 'check_conformity', return_value=False):
            assert self.fileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.fileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.fileDiffChecked.from_dict(data) == True
        assert self.fileDiffChecked.differences == {}
        assert self.fileDiffChecked.isEqual == True

        assert self.fileDiffChecked.from_dict(False) == False
        assert self.fileDiffChecked.from_dict({"bad": "dict"}) == False

        self.fileDiffChecked._readOnly = True
        assert self.fileDiffChecked.from_dict(data) == False
        self.fileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.fileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.fileDiffChecked) == "class not conform"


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

        for setTarget in (self.fileDiffChecked.set_target_from_file, self.fileDiffChecked.set_target_from_instance):
            self.fileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileDiffChecked.targetId == 55
            assert self.fileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.fileDiffChecked.targetClassName == "CustomFile"
            assert self.fileDiffChecked.targetClassId == 12
            assert self.fileDiffChecked.targetClassCode == 0x120
            assert self.fileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.fileDiffChecked.targetFileName == sourceFile.fileName
            assert self.fileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.fileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileDiffChecked.targetId == 55
            assert self.fileDiffChecked.targetFileSize == sourceFile.fileSize

        self.fileDiffChecked.lock()
        assert self.fileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.fileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileDiffChecked.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileDiffChecked.targetFilePath == "data/updated.txt"
        assert self.fileDiffChecked.targetFileName == "updated.txt"
        assert self.fileDiffChecked.targetFileSize == 88
        assert self.fileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileDiffChecked.targetId == 43
        assert self.fileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.fileDiffChecked.checksum

        assert self.fileDiffChecked.compare_instances(File(id=9), MainClass(id=9)) == False
        assert self.fileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file diff checked event_identity",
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
                FileDiffChecked.__init_from_dict__(instance.to_dict()),
                FileDiffChecked.__init_from_json__(instance.to_json()),
                FileDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = FileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]
