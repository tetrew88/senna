"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileComparisonEvent import *

class Test_fileComparisonEvent_u(unittest.TestCase):
    """
        testing class of the FileComparisonEvent

            attribute:
                fileComparisonEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    comparedId
                    comparedClassUuid
                    comparedClassName
                    comparedClassId
                    comparedClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_comparedId_conformity
                        check_comparedClassUuid_conformity
                        check_comparedClassName_conformity
                        check_comparedClassId_conformity
                        check_comparedClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_compared_from_instance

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
        self.fileComparisonEvent = FileComparisonEvent(
            id=1,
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
            event="file comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileComparisonEvent, FileComparisonEvent)
        assert isinstance(self.fileComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.fileComparisonEvent, FileEvent)
        assert isinstance(self.fileComparisonEvent, ClassEvent)
        assert isinstance(self.fileComparisonEvent, Event)
        assert isinstance(self.fileComparisonEvent, MainClass)
        assert isinstance(self.fileComparisonEvent, Exception)

        assert self.fileComparisonEvent.id == 1
        assert self.fileComparisonEvent.comparedId == 99
        assert self.fileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.fileComparisonEvent.comparedClassName == "TestComparedFile"
        assert self.fileComparisonEvent.comparedClassId == 11
        assert self.fileComparisonEvent.comparedClassCode == 0x101
        assert self.fileComparisonEvent.targetFilePath == "data/report.txt"
        assert self.fileComparisonEvent.targetFileName == "report.txt"
        assert self.fileComparisonEvent.targetFileSize == 100
        assert self.fileComparisonEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileComparisonEvent.targetId == 42
        assert self.fileComparisonEvent.eventType == "fileComparisonEvent"
        assert self.fileComparisonEvent.classType == "FileComparisonEvent"
        assert self.fileComparisonEvent.className == "FileComparisonEvent"
        assert self.fileComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileComparisonEvent"
        assert defaultEvent.event == "file comparison event"
        assert defaultEvent.classType == "FileComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FileComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FileComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            FileComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            FileComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileComparisonEvent.to_dict()
        createdEvent = FileComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileComparisonEvent.to_json()
        createdEvent = FileComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileComparisonEvent)
        assert createdEvent.comparedId == self.fileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.fileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileComparisonEvent.to_bytes()
        createdEvent = FileComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileComparisonEvent)
        assert createdEvent.comparedId == self.fileComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.fileComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.fileComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.fileComparisonEvent.comparedId = 150
        assert self.fileComparisonEvent.comparedId == 150

        self.fileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileComparisonEvent.comparedId = 200
        self.fileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.fileComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.fileComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.fileComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.fileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileComparisonEvent.comparedClassUuid = "blocked"
        self.fileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.fileComparisonEvent.comparedClassName == "TestComparedFile"

    def test_comparedClassName_setter(self):
        self.fileComparisonEvent.comparedClassName = "NewComparedFile"
        assert self.fileComparisonEvent.comparedClassName == "NewComparedFile"

        self.fileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileComparisonEvent.comparedClassName = "blocked"
        self.fileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.fileComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.fileComparisonEvent.comparedClassId = 22
        assert self.fileComparisonEvent.comparedClassId == 22

        self.fileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileComparisonEvent.comparedClassId = 33
        self.fileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.fileComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.fileComparisonEvent.comparedClassCode = 0x202
        assert self.fileComparisonEvent.comparedClassCode == 0x202

        self.fileComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileComparisonEvent.comparedClassCode = 0x303
        self.fileComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.fileComparisonEvent.check_comparedId_conformity() == True
        assert self.fileComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.fileComparisonEvent.check_comparedClassName_conformity() == True
        assert self.fileComparisonEvent.check_comparedClassId_conformity() == True
        assert self.fileComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.fileComparisonEvent, "_comparedId", new="bad"):
            assert self.fileComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.fileComparisonEvent, "_comparedClassUuid", new=123):
            assert self.fileComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.fileComparisonEvent, "_comparedClassName", new=123):
            assert self.fileComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.fileComparisonEvent, "_comparedClassId", new="bad"):
            assert self.fileComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.fileComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.fileComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.fileComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.fileComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = File(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.fileComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.fileComparisonEvent.comparedId == 202
        assert self.fileComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.fileComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.fileComparisonEvent.comparedClassId == 15
        assert self.fileComparisonEvent.comparedClassCode == 0x150

        assert self.fileComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.fileComparisonEvent._readOnly = True
        assert self.fileComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.fileComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedFile",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileComparisonEvent.update(updateData) == True
        assert self.fileComparisonEvent.id == 99
        assert self.fileComparisonEvent.comparedId == 303
        assert self.fileComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.fileComparisonEvent.comparedClassName == "UpdatedComparedFile"
        assert self.fileComparisonEvent.comparedClassId == 25
        assert self.fileComparisonEvent.comparedClassCode == 0x250
        assert self.fileComparisonEvent.targetId == 88

        assert self.fileComparisonEvent.update(False) == False
        assert self.fileComparisonEvent.update({"unknownOnly": 123}) == False

        self.fileComparisonEvent._readOnly = True
        assert self.fileComparisonEvent.update(updateData) == False
        self.fileComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFile"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.fileComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileComparisonEvent, 'check_conformity', return_value=False):
            assert self.fileComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFile"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.fileComparisonEvent.from_dict(data) == True
        assert self.fileComparisonEvent.comparedId == 404
        assert self.fileComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.fileComparisonEvent.comparedClassName == "FromDictComparedFile"
        assert self.fileComparisonEvent.comparedClassId == 44
        assert self.fileComparisonEvent.comparedClassCode == 0x440

        assert self.fileComparisonEvent.from_dict(False) == False
        assert self.fileComparisonEvent.from_dict({"bad": "dict"}) == False

        self.fileComparisonEvent._readOnly = True
        assert self.fileComparisonEvent.from_dict(data) == False
        self.fileComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFile" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.fileComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.fileComparisonEvent) == "class not conform"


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

        for setTarget in (self.fileComparisonEvent.set_target_from_file, self.fileComparisonEvent.set_target_from_instance):
            self.fileComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileComparisonEvent.targetId == 55
            assert self.fileComparisonEvent.targetClassUuid == sourceFile.uuid
            assert self.fileComparisonEvent.targetClassName == "CustomFile"
            assert self.fileComparisonEvent.targetClassId == 12
            assert self.fileComparisonEvent.targetClassCode == 0x120
            assert self.fileComparisonEvent.targetFilePath == sourceFile.filePath
            assert self.fileComparisonEvent.targetFileName == sourceFile.fileName
            assert self.fileComparisonEvent.targetFileSize == sourceFile.fileSize
            assert self.fileComparisonEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileComparisonEvent.targetId == 55
            assert self.fileComparisonEvent.targetFileSize == sourceFile.fileSize

        self.fileComparisonEvent.lock()
        assert self.fileComparisonEvent.set_target_from_file(sourceFile) == False
        assert self.fileComparisonEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileComparisonEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileComparisonEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileComparisonEvent.targetFilePath == "data/updated.txt"
        assert self.fileComparisonEvent.targetFileName == "updated.txt"
        assert self.fileComparisonEvent.targetFileSize == 88
        assert self.fileComparisonEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileComparisonEvent.targetId == 43
        assert self.fileComparisonEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileComparisonEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileComparisonEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileComparisonEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileComparisonEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileComparisonEvent, attrName, new=badValue):
                assert self.fileComparisonEvent.check_attributes_conformity() == False
                assert self.fileComparisonEvent.to_dict() == {}
                assert str(self.fileComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileComparisonEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileComparisonEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileComparisonEvent(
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
            event="file comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileComparisonEvent_identity",
            description="instance of file comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file comparison event_identity",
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
                FileComparisonEvent.__init_from_dict__(instance.to_dict()),
                FileComparisonEvent.__init_from_json__(instance.to_json()),
                FileComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
