"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemEqualityChecked import *

class Test_operatingSystemEqualityChecked_u(unittest.TestCase):
    """
        testing class of the OperatingSystemEqualityChecked

            attribute:
                operatingSystemEqualityChecked: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                check_equality
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemEqualityChecked(self, readOnly: bool = False):
        return OperatingSystemEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemEqualityChecked",
            event="operating system equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.operatingSystemEqualityChecked = self.build_operatingSystemEqualityChecked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemEqualityChecked, OperatingSystemEqualityChecked)
        assert isinstance(self.operatingSystemEqualityChecked, OperatingSystemComparisonEvent)
        assert isinstance(self.operatingSystemEqualityChecked, OperatingSystemEvent)
        assert isinstance(self.operatingSystemEqualityChecked, SystemComponentEqualityChecked)
        assert isinstance(self.operatingSystemEqualityChecked, SystemComponentComparisonEvent)
        assert isinstance(self.operatingSystemEqualityChecked, SystemComponentEvent)
        assert isinstance(self.operatingSystemEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.operatingSystemEqualityChecked, ClassEvent)
        assert isinstance(self.operatingSystemEqualityChecked, Event)
        assert isinstance(self.operatingSystemEqualityChecked, MainClass)
        assert isinstance(self.operatingSystemEqualityChecked, Exception)

        assert self.operatingSystemEqualityChecked.id == 1
        assert self.operatingSystemEqualityChecked.isEqual == False
        assert self.operatingSystemEqualityChecked.comparedId == 50
        assert self.operatingSystemEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.operatingSystemEqualityChecked.comparedClassName == "TestCompared"
        assert self.operatingSystemEqualityChecked.comparedClassId == 14
        assert self.operatingSystemEqualityChecked.comparedClassCode == 320
        assert self.operatingSystemEqualityChecked.targetOperatingSystemRelease == "11"
        assert self.operatingSystemEqualityChecked.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemEqualityChecked.targetComponentName == "test component"
        assert self.operatingSystemEqualityChecked.targetComponentType == "graphicCard"
        assert self.operatingSystemEqualityChecked.targetSystemId == 7
        assert self.operatingSystemEqualityChecked.targetId == 42
        assert self.operatingSystemEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemEqualityChecked.targetClassName == "TestTarget"
        assert self.operatingSystemEqualityChecked.targetClassId == 10
        assert self.operatingSystemEqualityChecked.targetClassCode == 256
        assert self.operatingSystemEqualityChecked.eventType == "operatingSystemEqualityChecked"
        assert self.operatingSystemEqualityChecked.event == "operating system equality checked"
        assert self.operatingSystemEqualityChecked.classType == "OperatingSystemEqualityChecked"
        assert self.operatingSystemEqualityChecked.className == "OperatingSystemEqualityChecked"
        assert self.operatingSystemEqualityChecked.isConform == True

    def test_creation(self):
        defaultOperatingSystemEqualityChecked = OperatingSystemEqualityChecked()
        assert defaultOperatingSystemEqualityChecked.id == 0
        assert defaultOperatingSystemEqualityChecked.readOnly == True
        assert defaultOperatingSystemEqualityChecked.isEqual == True
        assert defaultOperatingSystemEqualityChecked.comparedId == 0
        assert defaultOperatingSystemEqualityChecked.comparedClassUuid == ""
        assert defaultOperatingSystemEqualityChecked.comparedClassName == ""
        assert defaultOperatingSystemEqualityChecked.comparedClassId == 0
        assert defaultOperatingSystemEqualityChecked.comparedClassCode == 0
        assert defaultOperatingSystemEqualityChecked.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemEqualityChecked.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemEqualityChecked.targetComponentName == ""
        assert defaultOperatingSystemEqualityChecked.targetComponentType == ""
        assert defaultOperatingSystemEqualityChecked.targetSystemId == 0
        assert defaultOperatingSystemEqualityChecked.targetId == 0
        assert defaultOperatingSystemEqualityChecked.targetClassUuid == ""
        assert defaultOperatingSystemEqualityChecked.targetClassName == ""
        assert defaultOperatingSystemEqualityChecked.targetClassId == 0
        assert defaultOperatingSystemEqualityChecked.targetClassCode == 0
        assert defaultOperatingSystemEqualityChecked.eventType == "operatingSystemComparisonEvent"
        assert defaultOperatingSystemEqualityChecked.event == "operating system equality checked"
        assert defaultOperatingSystemEqualityChecked.eventCode == 0
        assert defaultOperatingSystemEqualityChecked.eventLevel == 0
        assert defaultOperatingSystemEqualityChecked.classType == "OperatingSystemEqualityChecked"
        assert defaultOperatingSystemEqualityChecked.className == "OperatingSystemEqualityChecked"
        assert defaultOperatingSystemEqualityChecked.isConform == True

        with self.assertRaises(OperatingSystemEqualityChecked):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(OperatingSystemComparisonEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemEqualityChecked
        with self.assertRaises(Event):
            raise defaultOperatingSystemEqualityChecked

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                OperatingSystemEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemEqualityChecked.to_dict()
        createdOperatingSystemEqualityChecked = OperatingSystemEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemEqualityChecked, OperatingSystemEqualityChecked)
        assert createdOperatingSystemEqualityChecked == self.operatingSystemEqualityChecked
        assert createdOperatingSystemEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemEqualityChecked = OperatingSystemEqualityChecked.__init_from_json__(self.operatingSystemEqualityChecked.to_json())
        assert isinstance(createdOperatingSystemEqualityChecked, OperatingSystemEqualityChecked)
        assert createdOperatingSystemEqualityChecked == self.operatingSystemEqualityChecked

        with self.assertRaises(TypeError):
            OperatingSystemEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemEqualityChecked = OperatingSystemEqualityChecked.__init_from_bytes__(self.operatingSystemEqualityChecked.to_bytes())
        assert isinstance(createdOperatingSystemEqualityChecked, OperatingSystemEqualityChecked)
        assert createdOperatingSystemEqualityChecked == self.operatingSystemEqualityChecked

        with self.assertRaises(TypeError):
            OperatingSystemEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isEqual", True, "bad_bool"),
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemEqualityChecked, attributeName, newValue)
            assert getattr(self.operatingSystemEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemEqualityChecked, attributeName, badValue)
            assert getattr(self.operatingSystemEqualityChecked, attributeName) == newValue

            self.operatingSystemEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemEqualityChecked, attributeName, newValue)
            self.operatingSystemEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemEqualityChecked, attributeName)
            setattr(self.operatingSystemEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemEqualityChecked.check_attributes_conformity() == False
            assert self.operatingSystemEqualityChecked.isConform == False
            assert str(self.operatingSystemEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.operatingSystemEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemEqualityChecked.set_target_from_instance(source) == True
        assert self.operatingSystemEqualityChecked.targetId == 55
        assert self.operatingSystemEqualityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemEqualityChecked.targetClassName == source.className
        assert self.operatingSystemEqualityChecked.targetClassId == 12
        assert self.operatingSystemEqualityChecked.targetClassCode == 0x120
        assert self.operatingSystemEqualityChecked.targetComponentName == source.componentName
        assert self.operatingSystemEqualityChecked.targetComponentType == source.componentType
        assert self.operatingSystemEqualityChecked.targetSystemId == source.systemId
        assert self.operatingSystemEqualityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEqualityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemEqualityChecked.set_target_from_instance(badSource) == False
        assert self.operatingSystemEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemEqualityChecked.set_target_from_instance(source) == False

        self.operatingSystemEqualityChecked.lock()
        assert self.operatingSystemEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemEqualityChecked.set_target_from_component(source) == True
        assert self.operatingSystemEqualityChecked.targetId == 55
        assert self.operatingSystemEqualityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemEqualityChecked.targetClassName == source.className
        assert self.operatingSystemEqualityChecked.targetClassId == 12
        assert self.operatingSystemEqualityChecked.targetClassCode == 0x120
        assert self.operatingSystemEqualityChecked.targetComponentName == source.componentName
        assert self.operatingSystemEqualityChecked.targetComponentType == source.componentType
        assert self.operatingSystemEqualityChecked.targetSystemId == source.systemId
        assert self.operatingSystemEqualityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEqualityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemEqualityChecked.set_target_from_component(badSource) == False
        assert self.operatingSystemEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemEqualityChecked.set_target_from_component(source) == False

        self.operatingSystemEqualityChecked.lock()
        assert self.operatingSystemEqualityChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.operatingSystemEqualityChecked.check_equality(source, same) == True
        assert self.operatingSystemEqualityChecked.isEqual == True
        assert self.operatingSystemEqualityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.operatingSystemEqualityChecked.check_equality(source, other) == True
        assert self.operatingSystemEqualityChecked.isEqual == False
        assert self.operatingSystemEqualityChecked.comparedClassUuid == other.uuid

        assert self.operatingSystemEqualityChecked.check_equality(source, SystemComponent()) == False
        assert self.operatingSystemEqualityChecked.check_equality(SystemComponent(), source) == False

        other._componentName = 123
        assert self.operatingSystemEqualityChecked.check_equality(source, other) == False
        assert self.operatingSystemEqualityChecked.check_equality(other, source) == False

        self.operatingSystemEqualityChecked.lock()
        assert self.operatingSystemEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemEqualityChecked.update({
            "isEqual": True,
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.operatingSystemEqualityChecked.isEqual == True
        assert self.operatingSystemEqualityChecked.comparedId == 51
        assert self.operatingSystemEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.operatingSystemEqualityChecked.comparedClassName == "NewCompared"
        assert self.operatingSystemEqualityChecked.comparedClassId == 15
        assert self.operatingSystemEqualityChecked.comparedClassCode == 321
        assert self.operatingSystemEqualityChecked.targetOperatingSystemRelease == "12"
        assert self.operatingSystemEqualityChecked.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemEqualityChecked.targetComponentName == "new component"
        assert self.operatingSystemEqualityChecked.targetComponentType == "soundCard"
        assert self.operatingSystemEqualityChecked.targetSystemId == 8
        assert self.operatingSystemEqualityChecked.targetId == 43
        assert self.operatingSystemEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemEqualityChecked.targetClassName == "NewTarget"
        assert self.operatingSystemEqualityChecked.targetClassId == 11
        assert self.operatingSystemEqualityChecked.targetClassCode == 257
        assert self.operatingSystemEqualityChecked.description == "updated"

        assert self.operatingSystemEqualityChecked.update({"unknownKey": 1}) == False
        assert self.operatingSystemEqualityChecked.update("not_a_dict") == False
        assert self.operatingSystemEqualityChecked.update({"readOnly": True}) == True
        assert self.operatingSystemEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemEqualityChecked.to_dict()
        assert data["isEqual"] == False
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemEqualityChecked.checksum
        assert "checksum" not in self.operatingSystemEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemEqualityChecked(readOnly=False)
        assert target.from_dict(self.operatingSystemEqualityChecked.to_dict()) == True
        assert target == self.operatingSystemEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemEqualityChecked)
        assert "isEqual: False" in text
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.operatingSystemEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemEqualityChecked.uuid == "restored-uuid"
        assert self.operatingSystemEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemEqualityChecked.checksum
        assert self.operatingSystemEqualityChecked.restore_identity({}) == False
        assert self.operatingSystemEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemEqualityChecked.clone()
            assert clone.uuid != self.operatingSystemEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemEqualityChecked = self.build_operatingSystemEqualityChecked(readOnly=True)
        assert lockedOperatingSystemEqualityChecked.unlock() == True
        assert lockedOperatingSystemEqualityChecked.instanceVersion == 2
        assert lockedOperatingSystemEqualityChecked.unlock() == False
        assert lockedOperatingSystemEqualityChecked.instanceVersion == 2
