"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemDiffChecked import *

class Test_operatingSystemDiffChecked_u(unittest.TestCase):
    """
        testing class of the OperatingSystemDiffChecked

            attribute:
                operatingSystemDiffChecked: class to test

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
                compare_instances
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemDiffChecked(self, readOnly: bool = False):
        return OperatingSystemDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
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
            eventType="operatingSystemDiffChecked",
            event="operating system diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDiffChecked",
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
            self.operatingSystemDiffChecked = self.build_operatingSystemDiffChecked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemDiffChecked, OperatingSystemDiffChecked)
        assert isinstance(self.operatingSystemDiffChecked, OperatingSystemComparisonEvent)
        assert isinstance(self.operatingSystemDiffChecked, OperatingSystemEvent)
        assert isinstance(self.operatingSystemDiffChecked, SystemComponentDiffChecked)
        assert isinstance(self.operatingSystemDiffChecked, SystemComponentComparisonEvent)
        assert isinstance(self.operatingSystemDiffChecked, SystemComponentEvent)
        assert isinstance(self.operatingSystemDiffChecked, ClassComparisonEvent)
        assert isinstance(self.operatingSystemDiffChecked, ClassEvent)
        assert isinstance(self.operatingSystemDiffChecked, Event)
        assert isinstance(self.operatingSystemDiffChecked, MainClass)
        assert isinstance(self.operatingSystemDiffChecked, Exception)

        assert self.operatingSystemDiffChecked.id == 1
        assert self.operatingSystemDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.operatingSystemDiffChecked.isEqual == False
        assert self.operatingSystemDiffChecked.comparedId == 50
        assert self.operatingSystemDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.operatingSystemDiffChecked.comparedClassName == "TestCompared"
        assert self.operatingSystemDiffChecked.comparedClassId == 14
        assert self.operatingSystemDiffChecked.comparedClassCode == 320
        assert self.operatingSystemDiffChecked.targetOperatingSystemRelease == "11"
        assert self.operatingSystemDiffChecked.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemDiffChecked.targetComponentName == "test component"
        assert self.operatingSystemDiffChecked.targetComponentType == "graphicCard"
        assert self.operatingSystemDiffChecked.targetSystemId == 7
        assert self.operatingSystemDiffChecked.targetId == 42
        assert self.operatingSystemDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemDiffChecked.targetClassName == "TestTarget"
        assert self.operatingSystemDiffChecked.targetClassId == 10
        assert self.operatingSystemDiffChecked.targetClassCode == 256
        assert self.operatingSystemDiffChecked.eventType == "operatingSystemDiffChecked"
        assert self.operatingSystemDiffChecked.event == "operating system diff checked"
        assert self.operatingSystemDiffChecked.classType == "OperatingSystemDiffChecked"
        assert self.operatingSystemDiffChecked.className == "OperatingSystemDiffChecked"
        assert self.operatingSystemDiffChecked.isConform == True

    def test_creation(self):
        defaultOperatingSystemDiffChecked = OperatingSystemDiffChecked()
        assert defaultOperatingSystemDiffChecked.id == 0
        assert defaultOperatingSystemDiffChecked.readOnly == True
        assert defaultOperatingSystemDiffChecked.differences == {}
        assert defaultOperatingSystemDiffChecked.isEqual == True
        assert defaultOperatingSystemDiffChecked.comparedId == 0
        assert defaultOperatingSystemDiffChecked.comparedClassUuid == ""
        assert defaultOperatingSystemDiffChecked.comparedClassName == ""
        assert defaultOperatingSystemDiffChecked.comparedClassId == 0
        assert defaultOperatingSystemDiffChecked.comparedClassCode == 0
        assert defaultOperatingSystemDiffChecked.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemDiffChecked.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemDiffChecked.targetComponentName == ""
        assert defaultOperatingSystemDiffChecked.targetComponentType == ""
        assert defaultOperatingSystemDiffChecked.targetSystemId == 0
        assert defaultOperatingSystemDiffChecked.targetId == 0
        assert defaultOperatingSystemDiffChecked.targetClassUuid == ""
        assert defaultOperatingSystemDiffChecked.targetClassName == ""
        assert defaultOperatingSystemDiffChecked.targetClassId == 0
        assert defaultOperatingSystemDiffChecked.targetClassCode == 0
        assert defaultOperatingSystemDiffChecked.eventType == "operatingSystemComparisonEvent"
        assert defaultOperatingSystemDiffChecked.event == "operating system diff checked"
        assert defaultOperatingSystemDiffChecked.eventCode == 0
        assert defaultOperatingSystemDiffChecked.eventLevel == 0
        assert defaultOperatingSystemDiffChecked.classType == "OperatingSystemDiffChecked"
        assert defaultOperatingSystemDiffChecked.className == "OperatingSystemDiffChecked"
        assert defaultOperatingSystemDiffChecked.isConform == True

        with self.assertRaises(OperatingSystemDiffChecked):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(OperatingSystemComparisonEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(SystemComponentDiffChecked):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemDiffChecked
        with self.assertRaises(Event):
            raise defaultOperatingSystemDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
                OperatingSystemDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemDiffChecked.to_dict()
        createdOperatingSystemDiffChecked = OperatingSystemDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemDiffChecked, OperatingSystemDiffChecked)
        assert createdOperatingSystemDiffChecked == self.operatingSystemDiffChecked
        assert createdOperatingSystemDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemDiffChecked = OperatingSystemDiffChecked.__init_from_json__(self.operatingSystemDiffChecked.to_json())
        assert isinstance(createdOperatingSystemDiffChecked, OperatingSystemDiffChecked)
        assert createdOperatingSystemDiffChecked == self.operatingSystemDiffChecked

        with self.assertRaises(TypeError):
            OperatingSystemDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemDiffChecked = OperatingSystemDiffChecked.__init_from_bytes__(self.operatingSystemDiffChecked.to_bytes())
        assert isinstance(createdOperatingSystemDiffChecked, OperatingSystemDiffChecked)
        assert createdOperatingSystemDiffChecked == self.operatingSystemDiffChecked

        with self.assertRaises(TypeError):
            OperatingSystemDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}, "bad_dict"),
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
            setattr(self.operatingSystemDiffChecked, attributeName, newValue)
            assert getattr(self.operatingSystemDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemDiffChecked, attributeName, badValue)
            assert getattr(self.operatingSystemDiffChecked, attributeName) == newValue

            self.operatingSystemDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemDiffChecked, attributeName, newValue)
            self.operatingSystemDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
            value = getattr(self.operatingSystemDiffChecked, attributeName)
            setattr(self.operatingSystemDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemDiffChecked.check_attributes_conformity() == False
            assert self.operatingSystemDiffChecked.isConform == False
            assert str(self.operatingSystemDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemDiffChecked, f"_{attributeName}", value)
            assert getattr(self.operatingSystemDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemDiffChecked.set_target_from_instance(source) == True
        assert self.operatingSystemDiffChecked.targetId == 55
        assert self.operatingSystemDiffChecked.targetClassUuid == source.uuid
        assert self.operatingSystemDiffChecked.targetClassName == source.className
        assert self.operatingSystemDiffChecked.targetClassId == 12
        assert self.operatingSystemDiffChecked.targetClassCode == 0x120
        assert self.operatingSystemDiffChecked.targetComponentName == source.componentName
        assert self.operatingSystemDiffChecked.targetComponentType == source.componentType
        assert self.operatingSystemDiffChecked.targetSystemId == source.systemId
        assert self.operatingSystemDiffChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDiffChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDiffChecked.set_target_from_instance(badSource) == False
        assert self.operatingSystemDiffChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDiffChecked.set_target_from_instance(source) == False

        self.operatingSystemDiffChecked.lock()
        assert self.operatingSystemDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemDiffChecked.set_target_from_component(source) == True
        assert self.operatingSystemDiffChecked.targetId == 55
        assert self.operatingSystemDiffChecked.targetClassUuid == source.uuid
        assert self.operatingSystemDiffChecked.targetClassName == source.className
        assert self.operatingSystemDiffChecked.targetClassId == 12
        assert self.operatingSystemDiffChecked.targetClassCode == 0x120
        assert self.operatingSystemDiffChecked.targetComponentName == source.componentName
        assert self.operatingSystemDiffChecked.targetComponentType == source.componentType
        assert self.operatingSystemDiffChecked.targetSystemId == source.systemId
        assert self.operatingSystemDiffChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDiffChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDiffChecked.set_target_from_component(badSource) == False
        assert self.operatingSystemDiffChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDiffChecked.set_target_from_component(source) == False

        self.operatingSystemDiffChecked.lock()
        assert self.operatingSystemDiffChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.operatingSystemDiffChecked.compare_instances(source, same) == True
        assert self.operatingSystemDiffChecked.isEqual == True
        assert self.operatingSystemDiffChecked.differences == {}
        assert self.operatingSystemDiffChecked.targetClassUuid == source.uuid
        assert self.operatingSystemDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.operatingSystemDiffChecked.compare_instances(source, other) == True
        assert self.operatingSystemDiffChecked.isEqual == False
        assert self.operatingSystemDiffChecked.comparedClassUuid == other.uuid
        assert self.operatingSystemDiffChecked.differences["componentName"] == {"old": source.componentName, "new": "other name"}

        assert self.operatingSystemDiffChecked.compare_instances(source, SystemComponent()) == False
        assert self.operatingSystemDiffChecked.compare_instances(SystemComponent(), source) == False

        other._componentName = 123
        assert self.operatingSystemDiffChecked.compare_instances(source, other) == False
        assert self.operatingSystemDiffChecked.compare_instances(other, source) == False

        self.operatingSystemDiffChecked.lock()
        assert self.operatingSystemDiffChecked.compare_instances(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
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
        assert self.operatingSystemDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.operatingSystemDiffChecked.isEqual == True
        assert self.operatingSystemDiffChecked.comparedId == 51
        assert self.operatingSystemDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.operatingSystemDiffChecked.comparedClassName == "NewCompared"
        assert self.operatingSystemDiffChecked.comparedClassId == 15
        assert self.operatingSystemDiffChecked.comparedClassCode == 321
        assert self.operatingSystemDiffChecked.targetOperatingSystemRelease == "12"
        assert self.operatingSystemDiffChecked.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemDiffChecked.targetComponentName == "new component"
        assert self.operatingSystemDiffChecked.targetComponentType == "soundCard"
        assert self.operatingSystemDiffChecked.targetSystemId == 8
        assert self.operatingSystemDiffChecked.targetId == 43
        assert self.operatingSystemDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemDiffChecked.targetClassName == "NewTarget"
        assert self.operatingSystemDiffChecked.targetClassId == 11
        assert self.operatingSystemDiffChecked.targetClassCode == 257
        assert self.operatingSystemDiffChecked.description == "updated"

        assert self.operatingSystemDiffChecked.update({"unknownKey": 1}) == False
        assert self.operatingSystemDiffChecked.update("not_a_dict") == False
        assert self.operatingSystemDiffChecked.update({"readOnly": True}) == True
        assert self.operatingSystemDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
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
        assert data["checksum"] == self.operatingSystemDiffChecked.checksum
        assert "checksum" not in self.operatingSystemDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemDiffChecked(readOnly=False)
        assert target.from_dict(self.operatingSystemDiffChecked.to_dict()) == True
        assert target == self.operatingSystemDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemDiffChecked)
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
        assert self.operatingSystemDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemDiffChecked.uuid == "restored-uuid"
        assert self.operatingSystemDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemDiffChecked.checksum
        assert self.operatingSystemDiffChecked.restore_identity({}) == False
        assert self.operatingSystemDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemDiffChecked.clone()
            assert clone.uuid != self.operatingSystemDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemDiffChecked = self.build_operatingSystemDiffChecked(readOnly=True)
        assert lockedOperatingSystemDiffChecked.unlock() == True
        assert lockedOperatingSystemDiffChecked.instanceVersion == 2
        assert lockedOperatingSystemDiffChecked.unlock() == False
        assert lockedOperatingSystemDiffChecked.instanceVersion == 2
