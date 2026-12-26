"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classDiffChecked import *

class Test_classDiffChecked_u(unittest.TestCase):
    """
        testing class of the ClassDiffChecked

            attribute:
                classDiffChecked: class to test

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
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classDiffChecked = ClassDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedClass",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classComparisonEvent",
            event="class diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDiffChecked, ClassDiffChecked)
        assert isinstance(self.classDiffChecked, ClassComparisonEvent)
        assert isinstance(self.classDiffChecked, ClassEvent)
        assert isinstance(self.classDiffChecked, Event)
        assert isinstance(self.classDiffChecked, MainClass)
        assert isinstance(self.classDiffChecked, Exception)

        assert self.classDiffChecked.id == 1
        assert self.classDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.classDiffChecked.isEqual == False
        assert self.classDiffChecked.comparedId == 99
        assert self.classDiffChecked.targetId == 42
        assert self.classDiffChecked.eventType == "classComparisonEvent"
        assert self.classDiffChecked.classType == "ClassDiffChecked"
        assert self.classDiffChecked.className == "ClassDiffChecked"
        assert self.classDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classComparisonEvent"
        assert defaultEvt.event == "class diff checked"
        assert defaultEvt.classType == "ClassDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassDiffChecked):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            ClassDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ClassDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDiffChecked.to_dict()
        createdEvent = ClassDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDiffChecked)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDiffChecked.to_json()
        createdEvent = ClassDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDiffChecked)
        assert createdEvent.differences == self.classDiffChecked.differences
        assert createdEvent.isEqual == self.classDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDiffChecked.to_bytes()
        createdEvent = ClassDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDiffChecked)
        assert createdEvent.differences == self.classDiffChecked.differences
        assert createdEvent.isEqual == self.classDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.classDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.classDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.classDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.classDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.classDiffChecked.differences = {}
        self.classDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.classDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.classDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.classDiffChecked.isEqual = True
        assert self.classDiffChecked.isEqual == True

        self.classDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.classDiffChecked.isEqual = False
        self.classDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.classDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.classDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.classDiffChecked, "_differences", new="bad"):
            assert self.classDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.classDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.classDiffChecked, "_isEqual", new="bad"):
            assert self.classDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classDiffChecked.check_attributes_conformity() == True

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.classDiffChecked.check_attributes_conformity() == False

        with patch.object(self.classDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.classDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = MainClass(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = MainClass(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.classDiffChecked.compare_instances(inst1, inst2) == True
        assert self.classDiffChecked.targetId == 10
        assert self.classDiffChecked.comparedId == 20
        assert self.classDiffChecked.isEqual == False
        assert self.classDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.classDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.classDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.classDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.classDiffChecked._readOnly = True
        assert self.classDiffChecked.compare_instances(inst1, inst2) == False
        self.classDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.classDiffChecked.update(updateData) == True
        assert self.classDiffChecked.id == 99
        assert self.classDiffChecked.differences == {}
        assert self.classDiffChecked.isEqual == True
        assert self.classDiffChecked.comparedId == 88

        assert self.classDiffChecked.update(False) == False
        assert self.classDiffChecked.update({"unknownOnly": 123}) == False

        self.classDiffChecked._readOnly = True
        assert self.classDiffChecked.update(updateData) == False
        self.classDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.classDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classDiffChecked, 'check_conformity', return_value=False):
            assert self.classDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.classDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.classDiffChecked.from_dict(data) == True
        assert self.classDiffChecked.differences == {}
        assert self.classDiffChecked.isEqual == True

        assert self.classDiffChecked.from_dict(False) == False
        assert self.classDiffChecked.from_dict({"bad": "dict"}) == False

        self.classDiffChecked._readOnly = True
        assert self.classDiffChecked.from_dict(data) == False
        self.classDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.classDiffChecked, 'check_conformity', return_value=False):
            assert str(self.classDiffChecked) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classComparisonEvent_identity",
            event="class diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassDiffChecked_identity",
            description="instance of class diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class diff checked event_identity",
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
                ClassDiffChecked.__init_from_dict__(instance.to_dict()),
                ClassDiffChecked.__init_from_json__(instance.to_json()),
                ClassDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = ClassDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]
