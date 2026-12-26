"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileEqualityChecked import *

class Test_fileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the FileEqualityChecked

            attribute:
                fileEqualityChecked: class to test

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
        self.fileEqualityChecked = FileEqualityChecked(
            id=1,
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
            event="file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileEqualityChecked",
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
        assert isinstance(self.fileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.fileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.fileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.fileEqualityChecked, FileEvent)
        assert isinstance(self.fileEqualityChecked, ClassEvent)
        assert isinstance(self.fileEqualityChecked, Event)
        assert isinstance(self.fileEqualityChecked, MainClass)
        assert isinstance(self.fileEqualityChecked, Exception)

        assert self.fileEqualityChecked.id == 1
        assert self.fileEqualityChecked.isEqual == False
        assert self.fileEqualityChecked.comparedId == 99
        assert self.fileEqualityChecked.targetFilePath == "data/report.txt"
        assert self.fileEqualityChecked.targetFileName == "report.txt"
        assert self.fileEqualityChecked.targetFileSize == 100
        assert self.fileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileEqualityChecked.targetId == 42
        assert self.fileEqualityChecked.eventType == "fileComparisonEvent"
        assert self.fileEqualityChecked.classType == "FileEqualityChecked"
        assert self.fileEqualityChecked.className == "FileEqualityChecked"
        assert self.fileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileComparisonEvent"
        assert defaultEvt.event == "file equality checked"
        assert defaultEvt.classType == "FileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileEqualityChecked):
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
            FileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            FileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileEqualityChecked.to_dict()
        createdEvent = FileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileEqualityChecked.to_json()
        createdEvent = FileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileEqualityChecked)
        assert createdEvent.isEqual == self.fileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.fileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileEqualityChecked.to_bytes()
        createdEvent = FileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileEqualityChecked)
        assert createdEvent.isEqual == self.fileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.fileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.fileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.fileEqualityChecked.isEqual = True
        assert self.fileEqualityChecked.isEqual == True

        self.fileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileEqualityChecked.isEqual = False
        self.fileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.fileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.fileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.fileEqualityChecked, "_isEqual", new="bad"):
            assert self.fileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.fileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.fileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = File(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = File(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.fileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.fileEqualityChecked.targetId == 10
        assert self.fileEqualityChecked.comparedId == 20
        assert self.fileEqualityChecked.isEqual == False

        assert self.fileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.fileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.fileEqualityChecked._readOnly = True
        assert self.fileEqualityChecked.check_equality(inst1, inst2) == False
        self.fileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileEqualityChecked.update(updateData) == True
        assert self.fileEqualityChecked.id == 99
        assert self.fileEqualityChecked.isEqual == True
        assert self.fileEqualityChecked.comparedId == 88

        assert self.fileEqualityChecked.update(False) == False
        assert self.fileEqualityChecked.update({"unknownOnly": 123}) == False

        self.fileEqualityChecked._readOnly = True
        assert self.fileEqualityChecked.update(updateData) == False
        self.fileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.fileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileEqualityChecked, 'check_conformity', return_value=False):
            assert self.fileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.fileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.fileEqualityChecked.from_dict(data) == True
        assert self.fileEqualityChecked.isEqual == True

        assert self.fileEqualityChecked.from_dict(False) == False
        assert self.fileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.fileEqualityChecked._readOnly = True
        assert self.fileEqualityChecked.from_dict(data) == False
        self.fileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.fileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.fileEqualityChecked) == "class not conform"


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

        for setTarget in (self.fileEqualityChecked.set_target_from_file, self.fileEqualityChecked.set_target_from_instance):
            self.fileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileEqualityChecked.targetId == 55
            assert self.fileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.fileEqualityChecked.targetClassName == "CustomFile"
            assert self.fileEqualityChecked.targetClassId == 12
            assert self.fileEqualityChecked.targetClassCode == 0x120
            assert self.fileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.fileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.fileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.fileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileEqualityChecked.targetId == 55
            assert self.fileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.fileEqualityChecked.lock()
        assert self.fileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.fileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileEqualityChecked.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileEqualityChecked.targetFilePath == "data/updated.txt"
        assert self.fileEqualityChecked.targetFileName == "updated.txt"
        assert self.fileEqualityChecked.targetFileSize == 88
        assert self.fileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileEqualityChecked.targetId == 43
        assert self.fileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.fileEqualityChecked.checksum

        assert self.fileEqualityChecked.check_equality(File(id=9), MainClass(id=9)) == False
        assert self.fileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileEqualityChecked(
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
            event="file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file equality checked event_identity",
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
                FileEqualityChecked.__init_from_dict__(instance.to_dict()),
                FileEqualityChecked.__init_from_json__(instance.to_json()),
                FileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
