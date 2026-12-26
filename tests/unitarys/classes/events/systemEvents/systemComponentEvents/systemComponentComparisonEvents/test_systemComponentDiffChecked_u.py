"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentDiffChecked import *

class Test_systemComponentDiffChecked_u(unittest.TestCase):
    """
        testing class of the SystemComponentDiffChecked

            attribute:
                systemComponentDiffChecked: class to test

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

    def build_systemComponentDiffChecked(self, readOnly: bool = False):
        return SystemComponentDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentDiffChecked",
            event="system component diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentDiffChecked",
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
            self.systemComponentDiffChecked = self.build_systemComponentDiffChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentDiffChecked, SystemComponentDiffChecked)
        assert isinstance(self.systemComponentDiffChecked, SystemComponentComparisonEvent)
        assert isinstance(self.systemComponentDiffChecked, SystemComponentEvent)
        assert isinstance(self.systemComponentDiffChecked, ClassComparisonEvent)
        assert isinstance(self.systemComponentDiffChecked, ClassEvent)
        assert isinstance(self.systemComponentDiffChecked, Event)
        assert isinstance(self.systemComponentDiffChecked, MainClass)
        assert isinstance(self.systemComponentDiffChecked, Exception)

        assert self.systemComponentDiffChecked.id == 1
        assert self.systemComponentDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.systemComponentDiffChecked.isEqual == False
        assert self.systemComponentDiffChecked.comparedId == 50
        assert self.systemComponentDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemComponentDiffChecked.comparedClassName == "TestCompared"
        assert self.systemComponentDiffChecked.comparedClassId == 14
        assert self.systemComponentDiffChecked.comparedClassCode == 320
        assert self.systemComponentDiffChecked.targetComponentName == "test component"
        assert self.systemComponentDiffChecked.targetComponentType == "graphicCard"
        assert self.systemComponentDiffChecked.targetSystemId == 7
        assert self.systemComponentDiffChecked.targetId == 42
        assert self.systemComponentDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentDiffChecked.targetClassName == "TestTarget"
        assert self.systemComponentDiffChecked.targetClassId == 10
        assert self.systemComponentDiffChecked.targetClassCode == 256
        assert self.systemComponentDiffChecked.eventType == "systemComponentDiffChecked"
        assert self.systemComponentDiffChecked.event == "system component diff checked"
        assert self.systemComponentDiffChecked.classType == "SystemComponentDiffChecked"
        assert self.systemComponentDiffChecked.className == "SystemComponentDiffChecked"
        assert self.systemComponentDiffChecked.isConform == True

    def test_creation(self):
        defaultSystemComponentDiffChecked = SystemComponentDiffChecked()
        assert defaultSystemComponentDiffChecked.id == 0
        assert defaultSystemComponentDiffChecked.readOnly == True
        assert defaultSystemComponentDiffChecked.differences == {}
        assert defaultSystemComponentDiffChecked.isEqual == True
        assert defaultSystemComponentDiffChecked.comparedId == 0
        assert defaultSystemComponentDiffChecked.comparedClassUuid == ""
        assert defaultSystemComponentDiffChecked.comparedClassName == ""
        assert defaultSystemComponentDiffChecked.comparedClassId == 0
        assert defaultSystemComponentDiffChecked.comparedClassCode == 0
        assert defaultSystemComponentDiffChecked.targetComponentName == ""
        assert defaultSystemComponentDiffChecked.targetComponentType == ""
        assert defaultSystemComponentDiffChecked.targetSystemId == 0
        assert defaultSystemComponentDiffChecked.targetId == 0
        assert defaultSystemComponentDiffChecked.targetClassUuid == ""
        assert defaultSystemComponentDiffChecked.targetClassName == ""
        assert defaultSystemComponentDiffChecked.targetClassId == 0
        assert defaultSystemComponentDiffChecked.targetClassCode == 0
        assert defaultSystemComponentDiffChecked.eventType == "systemComponentComparisonEvent"
        assert defaultSystemComponentDiffChecked.event == "system component diff checked"
        assert defaultSystemComponentDiffChecked.eventCode == 0
        assert defaultSystemComponentDiffChecked.eventLevel == 0
        assert defaultSystemComponentDiffChecked.classType == "SystemComponentDiffChecked"
        assert defaultSystemComponentDiffChecked.className == "SystemComponentDiffChecked"
        assert defaultSystemComponentDiffChecked.isConform == True

        with self.assertRaises(SystemComponentDiffChecked):
            raise defaultSystemComponentDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemComponentDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComponentDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentDiffChecked
        with self.assertRaises(Event):
            raise defaultSystemComponentDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                SystemComponentDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentDiffChecked.to_dict()
        createdSystemComponentDiffChecked = SystemComponentDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentDiffChecked, SystemComponentDiffChecked)
        assert createdSystemComponentDiffChecked == self.systemComponentDiffChecked
        assert createdSystemComponentDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentDiffChecked = SystemComponentDiffChecked.__init_from_json__(self.systemComponentDiffChecked.to_json())
        assert isinstance(createdSystemComponentDiffChecked, SystemComponentDiffChecked)
        assert createdSystemComponentDiffChecked == self.systemComponentDiffChecked

        with self.assertRaises(TypeError):
            SystemComponentDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentDiffChecked = SystemComponentDiffChecked.__init_from_bytes__(self.systemComponentDiffChecked.to_bytes())
        assert isinstance(createdSystemComponentDiffChecked, SystemComponentDiffChecked)
        assert createdSystemComponentDiffChecked == self.systemComponentDiffChecked

        with self.assertRaises(TypeError):
            SystemComponentDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentDiffChecked, attributeName, newValue)
            assert getattr(self.systemComponentDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentDiffChecked, attributeName, badValue)
            assert getattr(self.systemComponentDiffChecked, attributeName) == newValue

            self.systemComponentDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentDiffChecked, attributeName, newValue)
            self.systemComponentDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentDiffChecked, attributeName)
            setattr(self.systemComponentDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentDiffChecked.check_attributes_conformity() == False
            assert self.systemComponentDiffChecked.isConform == False
            assert str(self.systemComponentDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.systemComponentDiffChecked, f"_{attributeName}", value)
            assert getattr(self.systemComponentDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentDiffChecked.set_target_from_instance(source) == True
        assert self.systemComponentDiffChecked.targetId == 55
        assert self.systemComponentDiffChecked.targetClassUuid == source.uuid
        assert self.systemComponentDiffChecked.targetClassName == source.className
        assert self.systemComponentDiffChecked.targetClassId == 12
        assert self.systemComponentDiffChecked.targetClassCode == 0x120
        assert self.systemComponentDiffChecked.targetComponentName == source.componentName
        assert self.systemComponentDiffChecked.targetComponentType == source.componentType
        assert self.systemComponentDiffChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDiffChecked.set_target_from_instance(badSource) == False
        assert self.systemComponentDiffChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentDiffChecked.set_target_from_instance(source) == False

        self.systemComponentDiffChecked.lock()
        assert self.systemComponentDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentDiffChecked.set_target_from_component(source) == True
        assert self.systemComponentDiffChecked.targetId == 55
        assert self.systemComponentDiffChecked.targetClassUuid == source.uuid
        assert self.systemComponentDiffChecked.targetClassName == source.className
        assert self.systemComponentDiffChecked.targetClassId == 12
        assert self.systemComponentDiffChecked.targetClassCode == 0x120
        assert self.systemComponentDiffChecked.targetComponentName == source.componentName
        assert self.systemComponentDiffChecked.targetComponentType == source.componentType
        assert self.systemComponentDiffChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentDiffChecked.set_target_from_component(badSource) == False
        assert self.systemComponentDiffChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentDiffChecked.set_target_from_component(source) == False

        self.systemComponentDiffChecked.lock()
        assert self.systemComponentDiffChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemComponentDiffChecked.compare_instances(source, same) == True
        assert self.systemComponentDiffChecked.isEqual == True
        assert self.systemComponentDiffChecked.differences == {}
        assert self.systemComponentDiffChecked.targetClassUuid == source.uuid
        assert self.systemComponentDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.systemComponentDiffChecked.compare_instances(source, other) == True
        assert self.systemComponentDiffChecked.isEqual == False
        assert self.systemComponentDiffChecked.comparedClassUuid == other.uuid
        assert self.systemComponentDiffChecked.differences["componentName"] == {"old": source.componentName, "new": "other name"}

        assert self.systemComponentDiffChecked.compare_instances(source, MainClass()) == False
        assert self.systemComponentDiffChecked.compare_instances(MainClass(), source) == False

        other._componentName = 123
        assert self.systemComponentDiffChecked.compare_instances(source, other) == False
        assert self.systemComponentDiffChecked.compare_instances(other, source) == False

        self.systemComponentDiffChecked.lock()
        assert self.systemComponentDiffChecked.compare_instances(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
            "isEqual": True,
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.systemComponentDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.systemComponentDiffChecked.isEqual == True
        assert self.systemComponentDiffChecked.comparedId == 51
        assert self.systemComponentDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemComponentDiffChecked.comparedClassName == "NewCompared"
        assert self.systemComponentDiffChecked.comparedClassId == 15
        assert self.systemComponentDiffChecked.comparedClassCode == 321
        assert self.systemComponentDiffChecked.targetComponentName == "new component"
        assert self.systemComponentDiffChecked.targetComponentType == "soundCard"
        assert self.systemComponentDiffChecked.targetSystemId == 8
        assert self.systemComponentDiffChecked.targetId == 43
        assert self.systemComponentDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.systemComponentDiffChecked.targetClassName == "NewTarget"
        assert self.systemComponentDiffChecked.targetClassId == 11
        assert self.systemComponentDiffChecked.targetClassCode == 257
        assert self.systemComponentDiffChecked.description == "updated"

        assert self.systemComponentDiffChecked.update({"unknownKey": 1}) == False
        assert self.systemComponentDiffChecked.update("not_a_dict") == False
        assert self.systemComponentDiffChecked.update({"readOnly": True}) == True
        assert self.systemComponentDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
        assert data["isEqual"] == False
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentDiffChecked.checksum
        assert "checksum" not in self.systemComponentDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentDiffChecked(readOnly=False)
        assert target.from_dict(self.systemComponentDiffChecked.to_dict()) == True
        assert target == self.systemComponentDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentDiffChecked)
        assert "isEqual: False" in text
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.systemComponentDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentDiffChecked.uuid == "restored-uuid"
        assert self.systemComponentDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentDiffChecked.checksum
        assert self.systemComponentDiffChecked.restore_identity({}) == False
        assert self.systemComponentDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentDiffChecked.clone()
            assert clone.uuid != self.systemComponentDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentDiffChecked = self.build_systemComponentDiffChecked(readOnly=True)
        assert lockedSystemComponentDiffChecked.unlock() == True
        assert lockedSystemComponentDiffChecked.instanceVersion == 2
        assert lockedSystemComponentDiffChecked.unlock() == False
        assert lockedSystemComponentDiffChecked.instanceVersion == 2
