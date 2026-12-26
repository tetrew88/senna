"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderEqualityChecked import *

class Test_folderEqualityChecked_u(unittest.TestCase):
    """
        testing class of the FolderEqualityChecked

            attribute:
                folderEqualityChecked: class to test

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

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderEqualityChecked = FolderEqualityChecked(
            id=1,
            isEqual=False,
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
            event="folder equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderEqualityChecked, FolderEqualityChecked)
        assert isinstance(self.folderEqualityChecked, FolderComparisonEvent)
        assert isinstance(self.folderEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.folderEqualityChecked, FolderEvent)
        assert isinstance(self.folderEqualityChecked, ClassEvent)
        assert isinstance(self.folderEqualityChecked, Event)
        assert isinstance(self.folderEqualityChecked, MainClass)
        assert isinstance(self.folderEqualityChecked, Exception)

        assert self.folderEqualityChecked.id == 1
        assert self.folderEqualityChecked.isEqual == False
        assert self.folderEqualityChecked.comparedId == 99
        assert self.folderEqualityChecked.targetFolderPath == "data/reports"
        assert self.folderEqualityChecked.targetFolderName == "reports"
        assert self.folderEqualityChecked.targetFolderSize == 100
        assert self.folderEqualityChecked.targetFolderFileCount == 12
        assert self.folderEqualityChecked.targetId == 42
        assert self.folderEqualityChecked.eventType == "folderComparisonEvent"
        assert self.folderEqualityChecked.classType == "FolderEqualityChecked"
        assert self.folderEqualityChecked.className == "FolderEqualityChecked"
        assert self.folderEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderComparisonEvent"
        assert defaultEvt.event == "folder equality checked"
        assert defaultEvt.classType == "FolderEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FolderComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            FolderEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FolderEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderEqualityChecked.to_dict()
        createdEvent = FolderEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderEqualityChecked)
        assert isinstance(createdEvent, FolderComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderEqualityChecked.to_json()
        createdEvent = FolderEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderEqualityChecked)
        assert createdEvent.isEqual == self.folderEqualityChecked.isEqual
        assert createdEvent.comparedId == self.folderEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderEqualityChecked.to_bytes()
        createdEvent = FolderEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderEqualityChecked)
        assert createdEvent.isEqual == self.folderEqualityChecked.isEqual
        assert createdEvent.comparedId == self.folderEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.folderEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.folderEqualityChecked.isEqual = True
        assert self.folderEqualityChecked.isEqual == True

        self.folderEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderEqualityChecked.isEqual = False
        self.folderEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.folderEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.folderEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.folderEqualityChecked, "_isEqual", new="bad"):
            assert self.folderEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderEqualityChecked.check_attributes_conformity() == True

        with patch.object(FolderComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.folderEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.folderEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = Folder(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Folder(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.folderEqualityChecked.check_equality(inst1, inst2) == True
        assert self.folderEqualityChecked.targetId == 10
        assert self.folderEqualityChecked.comparedId == 20
        assert self.folderEqualityChecked.isEqual == False

        assert self.folderEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.folderEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.folderEqualityChecked._readOnly = True
        assert self.folderEqualityChecked.check_equality(inst1, inst2) == False
        self.folderEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderEqualityChecked.update(updateData) == True
        assert self.folderEqualityChecked.id == 99
        assert self.folderEqualityChecked.isEqual == True
        assert self.folderEqualityChecked.comparedId == 88

        assert self.folderEqualityChecked.update(False) == False
        assert self.folderEqualityChecked.update({"unknownOnly": 123}) == False

        self.folderEqualityChecked._readOnly = True
        assert self.folderEqualityChecked.update(updateData) == False
        self.folderEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.folderEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderEqualityChecked, 'check_conformity', return_value=False):
            assert self.folderEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.folderEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.folderEqualityChecked.from_dict(data) == True
        assert self.folderEqualityChecked.isEqual == True

        assert self.folderEqualityChecked.from_dict(False) == False
        assert self.folderEqualityChecked.from_dict({"bad": "dict"}) == False

        self.folderEqualityChecked._readOnly = True
        assert self.folderEqualityChecked.from_dict(data) == False
        self.folderEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.folderEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.folderEqualityChecked) == "class not conform"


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

        for setTarget in (self.folderEqualityChecked.set_target_from_folder, self.folderEqualityChecked.set_target_from_instance):
            self.folderEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderEqualityChecked.targetId == 55
            assert self.folderEqualityChecked.targetClassUuid == sourceFolder.uuid
            assert self.folderEqualityChecked.targetClassName == "CustomFolder"
            assert self.folderEqualityChecked.targetClassId == 12
            assert self.folderEqualityChecked.targetClassCode == 0x120
            assert self.folderEqualityChecked.targetFolderPath == sourceFolder.folderPath
            assert self.folderEqualityChecked.targetFolderName == sourceFolder.folderName
            assert self.folderEqualityChecked.targetFolderSize == sourceFolder.folderSize
            assert self.folderEqualityChecked.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderEqualityChecked.targetId == 55
            assert self.folderEqualityChecked.targetFolderSize == sourceFolder.folderSize

        self.folderEqualityChecked.lock()
        assert self.folderEqualityChecked.set_target_from_folder(sourceFolder) == False
        assert self.folderEqualityChecked.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderEqualityChecked.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderEqualityChecked.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderEqualityChecked.targetFolderPath == "data/updated"
        assert self.folderEqualityChecked.targetFolderName == "updated"
        assert self.folderEqualityChecked.targetFolderSize == 88
        assert self.folderEqualityChecked.targetFolderFileCount == 8
        assert self.folderEqualityChecked.targetId == 43
        assert self.folderEqualityChecked.readOnly == True


    def test_not_folder_instance_is_refused(self):
        checksum = self.folderEqualityChecked.checksum

        assert self.folderEqualityChecked.check_equality(Folder(id=9), MainClass(id=9)) == False
        assert self.folderEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderEqualityChecked(
            isEqual=False,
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
            event="folder equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderEqualityChecked_identity",
            description="instance of folder equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder equality checked event_identity",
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
                FolderEqualityChecked.__init_from_dict__(instance.to_dict()),
                FolderEqualityChecked.__init_from_json__(instance.to_json()),
                FolderEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
