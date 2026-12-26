"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderComparisonEvent import *

class Test_folderComparisonEvent_u(unittest.TestCase):
    """
        testing class of the FolderComparisonEvent

            attribute:
                folderComparisonEvent: class to test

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

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderComparisonEvent = FolderComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFolder",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderComparisonEvent",
            event="folder comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderComparisonEvent, FolderComparisonEvent)
        assert isinstance(self.folderComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.folderComparisonEvent, FolderEvent)
        assert isinstance(self.folderComparisonEvent, ClassEvent)
        assert isinstance(self.folderComparisonEvent, Event)
        assert isinstance(self.folderComparisonEvent, MainClass)
        assert isinstance(self.folderComparisonEvent, Exception)

        assert self.folderComparisonEvent.id == 1
        assert self.folderComparisonEvent.comparedId == 99
        assert self.folderComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.folderComparisonEvent.comparedClassName == "TestComparedFolder"
        assert self.folderComparisonEvent.comparedClassId == 11
        assert self.folderComparisonEvent.comparedClassCode == 0x101
        assert self.folderComparisonEvent.targetFolderPath == "data/reports"
        assert self.folderComparisonEvent.targetFolderName == "reports"
        assert self.folderComparisonEvent.targetFolderSize == 100
        assert self.folderComparisonEvent.targetFolderFileCount == 12
        assert self.folderComparisonEvent.targetId == 42
        assert self.folderComparisonEvent.eventType == "folderComparisonEvent"
        assert self.folderComparisonEvent.classType == "FolderComparisonEvent"
        assert self.folderComparisonEvent.className == "FolderComparisonEvent"
        assert self.folderComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderComparisonEvent"
        assert defaultEvent.event == "folder comparison event"
        assert defaultEvent.classType == "FolderComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FolderComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FolderComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            FolderComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            FolderComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderComparisonEvent.to_dict()
        createdEvent = FolderComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderComparisonEvent.to_json()
        createdEvent = FolderComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderComparisonEvent)
        assert createdEvent.comparedId == self.folderComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.folderComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderComparisonEvent.to_bytes()
        createdEvent = FolderComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderComparisonEvent)
        assert createdEvent.comparedId == self.folderComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.folderComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.folderComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.folderComparisonEvent.comparedId = 150
        assert self.folderComparisonEvent.comparedId == 150

        self.folderComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderComparisonEvent.comparedId = 200
        self.folderComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.folderComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.folderComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.folderComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.folderComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderComparisonEvent.comparedClassUuid = "blocked"
        self.folderComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.folderComparisonEvent.comparedClassName == "TestComparedFolder"

    def test_comparedClassName_setter(self):
        self.folderComparisonEvent.comparedClassName = "NewComparedFolder"
        assert self.folderComparisonEvent.comparedClassName == "NewComparedFolder"

        self.folderComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderComparisonEvent.comparedClassName = "blocked"
        self.folderComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.folderComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.folderComparisonEvent.comparedClassId = 22
        assert self.folderComparisonEvent.comparedClassId == 22

        self.folderComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderComparisonEvent.comparedClassId = 33
        self.folderComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.folderComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.folderComparisonEvent.comparedClassCode = 0x202
        assert self.folderComparisonEvent.comparedClassCode == 0x202

        self.folderComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderComparisonEvent.comparedClassCode = 0x303
        self.folderComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.folderComparisonEvent.check_comparedId_conformity() == True
        assert self.folderComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.folderComparisonEvent.check_comparedClassName_conformity() == True
        assert self.folderComparisonEvent.check_comparedClassId_conformity() == True
        assert self.folderComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.folderComparisonEvent, "_comparedId", new="bad"):
            assert self.folderComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.folderComparisonEvent, "_comparedClassUuid", new=123):
            assert self.folderComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.folderComparisonEvent, "_comparedClassName", new=123):
            assert self.folderComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.folderComparisonEvent, "_comparedClassId", new="bad"):
            assert self.folderComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.folderComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.folderComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.folderComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.folderComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = Folder(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.folderComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.folderComparisonEvent.comparedId == 202
        assert self.folderComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.folderComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.folderComparisonEvent.comparedClassId == 15
        assert self.folderComparisonEvent.comparedClassCode == 0x150

        assert self.folderComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.folderComparisonEvent._readOnly = True
        assert self.folderComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.folderComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedFolder",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderComparisonEvent.update(updateData) == True
        assert self.folderComparisonEvent.id == 99
        assert self.folderComparisonEvent.comparedId == 303
        assert self.folderComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.folderComparisonEvent.comparedClassName == "UpdatedComparedFolder"
        assert self.folderComparisonEvent.comparedClassId == 25
        assert self.folderComparisonEvent.comparedClassCode == 0x250
        assert self.folderComparisonEvent.targetId == 88

        assert self.folderComparisonEvent.update(False) == False
        assert self.folderComparisonEvent.update({"unknownOnly": 123}) == False

        self.folderComparisonEvent._readOnly = True
        assert self.folderComparisonEvent.update(updateData) == False
        self.folderComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedFolder"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.folderComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderComparisonEvent, 'check_conformity', return_value=False):
            assert self.folderComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedFolder"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.folderComparisonEvent.from_dict(data) == True
        assert self.folderComparisonEvent.comparedId == 404
        assert self.folderComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.folderComparisonEvent.comparedClassName == "FromDictComparedFolder"
        assert self.folderComparisonEvent.comparedClassId == 44
        assert self.folderComparisonEvent.comparedClassCode == 0x440

        assert self.folderComparisonEvent.from_dict(False) == False
        assert self.folderComparisonEvent.from_dict({"bad": "dict"}) == False

        self.folderComparisonEvent._readOnly = True
        assert self.folderComparisonEvent.from_dict(data) == False
        self.folderComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedFolder" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.folderComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.folderComparisonEvent) == "class not conform"


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderComparisonEvent.set_target_from_folder, self.folderComparisonEvent.set_target_from_instance):
            self.folderComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderComparisonEvent.targetId == 55
            assert self.folderComparisonEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderComparisonEvent.targetClassName == "CustomFolder"
            assert self.folderComparisonEvent.targetClassId == 12
            assert self.folderComparisonEvent.targetClassCode == 0x120
            assert self.folderComparisonEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderComparisonEvent.targetFolderName == sourceFolder.folderName
            assert self.folderComparisonEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderComparisonEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderComparisonEvent.targetId == 55
            assert self.folderComparisonEvent.targetFolderSize == sourceFolder.folderSize

        self.folderComparisonEvent.lock()
        assert self.folderComparisonEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderComparisonEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderComparisonEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderComparisonEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderComparisonEvent.targetFolderPath == "data/updated"
        assert self.folderComparisonEvent.targetFolderName == "updated"
        assert self.folderComparisonEvent.targetFolderSize == 88
        assert self.folderComparisonEvent.targetFolderFileCount == 8
        assert self.folderComparisonEvent.targetId == 43
        assert self.folderComparisonEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderComparisonEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderComparisonEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderComparisonEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderComparisonEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderComparisonEvent, attrName, new=badValue):
                assert self.folderComparisonEvent.check_attributes_conformity() == False
                assert self.folderComparisonEvent.to_dict() == {}
                assert str(self.folderComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderComparisonEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderComparisonEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderComparisonEvent_identity",
            event="folder comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderComparisonEvent_identity",
            description="instance of folder comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder comparison event_identity",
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
                FolderComparisonEvent.__init_from_dict__(instance.to_dict()),
                FolderComparisonEvent.__init_from_json__(instance.to_json()),
                FolderComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
