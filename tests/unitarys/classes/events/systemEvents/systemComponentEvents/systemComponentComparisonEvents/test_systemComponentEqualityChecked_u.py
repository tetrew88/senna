"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentEqualityChecked import *

class Test_systemComponentEqualityChecked_u(unittest.TestCase):
    """
        testing class of the SystemComponentEqualityChecked

            attribute:
                systemComponentEqualityChecked: class to test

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

    def build_systemComponentEqualityChecked(self, readOnly: bool = False):
        return SystemComponentEqualityChecked(
            id=1,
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
            eventType="systemComponentEqualityChecked",
            event="system component equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentEqualityChecked",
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
            self.systemComponentEqualityChecked = self.build_systemComponentEqualityChecked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentEqualityChecked, SystemComponentEqualityChecked)
        assert isinstance(self.systemComponentEqualityChecked, SystemComponentComparisonEvent)
        assert isinstance(self.systemComponentEqualityChecked, SystemComponentEvent)
        assert isinstance(self.systemComponentEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.systemComponentEqualityChecked, ClassEvent)
        assert isinstance(self.systemComponentEqualityChecked, Event)
        assert isinstance(self.systemComponentEqualityChecked, MainClass)
        assert isinstance(self.systemComponentEqualityChecked, Exception)

        assert self.systemComponentEqualityChecked.id == 1
        assert self.systemComponentEqualityChecked.isEqual == False
        assert self.systemComponentEqualityChecked.comparedId == 50
        assert self.systemComponentEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemComponentEqualityChecked.comparedClassName == "TestCompared"
        assert self.systemComponentEqualityChecked.comparedClassId == 14
        assert self.systemComponentEqualityChecked.comparedClassCode == 320
        assert self.systemComponentEqualityChecked.targetComponentName == "test component"
        assert self.systemComponentEqualityChecked.targetComponentType == "graphicCard"
        assert self.systemComponentEqualityChecked.targetSystemId == 7
        assert self.systemComponentEqualityChecked.targetId == 42
        assert self.systemComponentEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentEqualityChecked.targetClassName == "TestTarget"
        assert self.systemComponentEqualityChecked.targetClassId == 10
        assert self.systemComponentEqualityChecked.targetClassCode == 256
        assert self.systemComponentEqualityChecked.eventType == "systemComponentEqualityChecked"
        assert self.systemComponentEqualityChecked.event == "system component equality checked"
        assert self.systemComponentEqualityChecked.classType == "SystemComponentEqualityChecked"
        assert self.systemComponentEqualityChecked.className == "SystemComponentEqualityChecked"
        assert self.systemComponentEqualityChecked.isConform == True

    def test_creation(self):
        defaultSystemComponentEqualityChecked = SystemComponentEqualityChecked()
        assert defaultSystemComponentEqualityChecked.id == 0
        assert defaultSystemComponentEqualityChecked.readOnly == True
        assert defaultSystemComponentEqualityChecked.isEqual == True
        assert defaultSystemComponentEqualityChecked.comparedId == 0
        assert defaultSystemComponentEqualityChecked.comparedClassUuid == ""
        assert defaultSystemComponentEqualityChecked.comparedClassName == ""
        assert defaultSystemComponentEqualityChecked.comparedClassId == 0
        assert defaultSystemComponentEqualityChecked.comparedClassCode == 0
        assert defaultSystemComponentEqualityChecked.targetComponentName == ""
        assert defaultSystemComponentEqualityChecked.targetComponentType == ""
        assert defaultSystemComponentEqualityChecked.targetSystemId == 0
        assert defaultSystemComponentEqualityChecked.targetId == 0
        assert defaultSystemComponentEqualityChecked.targetClassUuid == ""
        assert defaultSystemComponentEqualityChecked.targetClassName == ""
        assert defaultSystemComponentEqualityChecked.targetClassId == 0
        assert defaultSystemComponentEqualityChecked.targetClassCode == 0
        assert defaultSystemComponentEqualityChecked.eventType == "systemComponentComparisonEvent"
        assert defaultSystemComponentEqualityChecked.event == "system component equality checked"
        assert defaultSystemComponentEqualityChecked.eventCode == 0
        assert defaultSystemComponentEqualityChecked.eventLevel == 0
        assert defaultSystemComponentEqualityChecked.classType == "SystemComponentEqualityChecked"
        assert defaultSystemComponentEqualityChecked.className == "SystemComponentEqualityChecked"
        assert defaultSystemComponentEqualityChecked.isConform == True

        with self.assertRaises(SystemComponentEqualityChecked):
            raise defaultSystemComponentEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemComponentEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComponentEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentEqualityChecked
        with self.assertRaises(Event):
            raise defaultSystemComponentEqualityChecked

        for attributeName, badValue in [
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
                SystemComponentEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentEqualityChecked.to_dict()
        createdSystemComponentEqualityChecked = SystemComponentEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentEqualityChecked, SystemComponentEqualityChecked)
        assert createdSystemComponentEqualityChecked == self.systemComponentEqualityChecked
        assert createdSystemComponentEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentEqualityChecked = SystemComponentEqualityChecked.__init_from_json__(self.systemComponentEqualityChecked.to_json())
        assert isinstance(createdSystemComponentEqualityChecked, SystemComponentEqualityChecked)
        assert createdSystemComponentEqualityChecked == self.systemComponentEqualityChecked

        with self.assertRaises(TypeError):
            SystemComponentEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentEqualityChecked = SystemComponentEqualityChecked.__init_from_bytes__(self.systemComponentEqualityChecked.to_bytes())
        assert isinstance(createdSystemComponentEqualityChecked, SystemComponentEqualityChecked)
        assert createdSystemComponentEqualityChecked == self.systemComponentEqualityChecked

        with self.assertRaises(TypeError):
            SystemComponentEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.systemComponentEqualityChecked, attributeName, newValue)
            assert getattr(self.systemComponentEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentEqualityChecked, attributeName, badValue)
            assert getattr(self.systemComponentEqualityChecked, attributeName) == newValue

            self.systemComponentEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentEqualityChecked, attributeName, newValue)
            self.systemComponentEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.systemComponentEqualityChecked, attributeName)
            setattr(self.systemComponentEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentEqualityChecked.check_attributes_conformity() == False
            assert self.systemComponentEqualityChecked.isConform == False
            assert str(self.systemComponentEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemComponentEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.systemComponentEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentEqualityChecked.set_target_from_instance(source) == True
        assert self.systemComponentEqualityChecked.targetId == 55
        assert self.systemComponentEqualityChecked.targetClassUuid == source.uuid
        assert self.systemComponentEqualityChecked.targetClassName == source.className
        assert self.systemComponentEqualityChecked.targetClassId == 12
        assert self.systemComponentEqualityChecked.targetClassCode == 0x120
        assert self.systemComponentEqualityChecked.targetComponentName == source.componentName
        assert self.systemComponentEqualityChecked.targetComponentType == source.componentType
        assert self.systemComponentEqualityChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentEqualityChecked.set_target_from_instance(badSource) == False
        assert self.systemComponentEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentEqualityChecked.set_target_from_instance(source) == False

        self.systemComponentEqualityChecked.lock()
        assert self.systemComponentEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentEqualityChecked.set_target_from_component(source) == True
        assert self.systemComponentEqualityChecked.targetId == 55
        assert self.systemComponentEqualityChecked.targetClassUuid == source.uuid
        assert self.systemComponentEqualityChecked.targetClassName == source.className
        assert self.systemComponentEqualityChecked.targetClassId == 12
        assert self.systemComponentEqualityChecked.targetClassCode == 0x120
        assert self.systemComponentEqualityChecked.targetComponentName == source.componentName
        assert self.systemComponentEqualityChecked.targetComponentType == source.componentType
        assert self.systemComponentEqualityChecked.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentEqualityChecked.set_target_from_component(badSource) == False
        assert self.systemComponentEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.systemComponentEqualityChecked.set_target_from_component(source) == False

        self.systemComponentEqualityChecked.lock()
        assert self.systemComponentEqualityChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemComponentEqualityChecked.check_equality(source, same) == True
        assert self.systemComponentEqualityChecked.isEqual == True
        assert self.systemComponentEqualityChecked.targetClassUuid == source.uuid
        assert self.systemComponentEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.systemComponentEqualityChecked.check_equality(source, other) == True
        assert self.systemComponentEqualityChecked.isEqual == False
        assert self.systemComponentEqualityChecked.comparedClassUuid == other.uuid

        assert self.systemComponentEqualityChecked.check_equality(source, MainClass()) == False
        assert self.systemComponentEqualityChecked.check_equality(MainClass(), source) == False

        other._componentName = 123
        assert self.systemComponentEqualityChecked.check_equality(source, other) == False
        assert self.systemComponentEqualityChecked.check_equality(other, source) == False

        self.systemComponentEqualityChecked.lock()
        assert self.systemComponentEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentEqualityChecked.update({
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
        assert self.systemComponentEqualityChecked.isEqual == True
        assert self.systemComponentEqualityChecked.comparedId == 51
        assert self.systemComponentEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemComponentEqualityChecked.comparedClassName == "NewCompared"
        assert self.systemComponentEqualityChecked.comparedClassId == 15
        assert self.systemComponentEqualityChecked.comparedClassCode == 321
        assert self.systemComponentEqualityChecked.targetComponentName == "new component"
        assert self.systemComponentEqualityChecked.targetComponentType == "soundCard"
        assert self.systemComponentEqualityChecked.targetSystemId == 8
        assert self.systemComponentEqualityChecked.targetId == 43
        assert self.systemComponentEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemComponentEqualityChecked.targetClassName == "NewTarget"
        assert self.systemComponentEqualityChecked.targetClassId == 11
        assert self.systemComponentEqualityChecked.targetClassCode == 257
        assert self.systemComponentEqualityChecked.description == "updated"

        assert self.systemComponentEqualityChecked.update({"unknownKey": 1}) == False
        assert self.systemComponentEqualityChecked.update("not_a_dict") == False
        assert self.systemComponentEqualityChecked.update({"readOnly": True}) == True
        assert self.systemComponentEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentEqualityChecked.to_dict()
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
        assert data["checksum"] == self.systemComponentEqualityChecked.checksum
        assert "checksum" not in self.systemComponentEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentEqualityChecked(readOnly=False)
        assert target.from_dict(self.systemComponentEqualityChecked.to_dict()) == True
        assert target == self.systemComponentEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentEqualityChecked)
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
        assert self.systemComponentEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentEqualityChecked.uuid == "restored-uuid"
        assert self.systemComponentEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentEqualityChecked.checksum
        assert self.systemComponentEqualityChecked.restore_identity({}) == False
        assert self.systemComponentEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentEqualityChecked.clone()
            assert clone.uuid != self.systemComponentEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentEqualityChecked = self.build_systemComponentEqualityChecked(readOnly=True)
        assert lockedSystemComponentEqualityChecked.unlock() == True
        assert lockedSystemComponentEqualityChecked.instanceVersion == 2
        assert lockedSystemComponentEqualityChecked.unlock() == False
        assert lockedSystemComponentEqualityChecked.instanceVersion == 2
