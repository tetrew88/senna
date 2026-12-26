"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *

class Test_incompatibleSystemComponentComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleSystemComponentComparison

            attribute:
                incompatibleSystemComponentComparison: class to test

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
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_incompatibleSystemComponentComparison(self, readOnly: bool = False):
        return IncompatibleSystemComponentComparison(
            id=1,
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
            eventType="incompatibleSystemComponentComparison",
            event="incompatible system component comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemComponentComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemComponentComparison",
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
            self.incompatibleSystemComponentComparison = self.build_incompatibleSystemComponentComparison()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleSystemComponentComparison, IncompatibleSystemComponentComparison)
        assert isinstance(self.incompatibleSystemComponentComparison, SystemComponentComparisonError)
        assert isinstance(self.incompatibleSystemComponentComparison, SystemComponentError)
        assert isinstance(self.incompatibleSystemComponentComparison, SystemComponentEvent)
        assert isinstance(self.incompatibleSystemComponentComparison, ClassComparisonError)
        assert isinstance(self.incompatibleSystemComponentComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleSystemComponentComparison, ClassError)
        assert isinstance(self.incompatibleSystemComponentComparison, ClassEvent)
        assert isinstance(self.incompatibleSystemComponentComparison, Error)
        assert isinstance(self.incompatibleSystemComponentComparison, Event)
        assert isinstance(self.incompatibleSystemComponentComparison, MainClass)
        assert isinstance(self.incompatibleSystemComponentComparison, Exception)

        assert self.incompatibleSystemComponentComparison.id == 1
        assert self.incompatibleSystemComponentComparison.comparedId == 50
        assert self.incompatibleSystemComponentComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleSystemComponentComparison.comparedClassName == "TestCompared"
        assert self.incompatibleSystemComponentComparison.comparedClassId == 14
        assert self.incompatibleSystemComponentComparison.comparedClassCode == 320
        assert self.incompatibleSystemComponentComparison.targetComponentName == "test component"
        assert self.incompatibleSystemComponentComparison.targetComponentType == "graphicCard"
        assert self.incompatibleSystemComponentComparison.targetSystemId == 7
        assert self.incompatibleSystemComponentComparison.targetId == 42
        assert self.incompatibleSystemComponentComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleSystemComponentComparison.targetClassName == "TestTarget"
        assert self.incompatibleSystemComponentComparison.targetClassId == 10
        assert self.incompatibleSystemComponentComparison.targetClassCode == 256
        assert self.incompatibleSystemComponentComparison.eventType == "incompatibleSystemComponentComparison"
        assert self.incompatibleSystemComponentComparison.event == "incompatible system component comparison"
        assert self.incompatibleSystemComponentComparison.classType == "IncompatibleSystemComponentComparison"
        assert self.incompatibleSystemComponentComparison.className == "IncompatibleSystemComponentComparison"
        assert self.incompatibleSystemComponentComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleSystemComponentComparison = IncompatibleSystemComponentComparison()
        assert defaultIncompatibleSystemComponentComparison.id == 0
        assert defaultIncompatibleSystemComponentComparison.readOnly == True
        assert defaultIncompatibleSystemComponentComparison.comparedId == 0
        assert defaultIncompatibleSystemComponentComparison.comparedClassUuid == ""
        assert defaultIncompatibleSystemComponentComparison.comparedClassName == ""
        assert defaultIncompatibleSystemComponentComparison.comparedClassId == 0
        assert defaultIncompatibleSystemComponentComparison.comparedClassCode == 0
        assert defaultIncompatibleSystemComponentComparison.targetComponentName == ""
        assert defaultIncompatibleSystemComponentComparison.targetComponentType == ""
        assert defaultIncompatibleSystemComponentComparison.targetSystemId == 0
        assert defaultIncompatibleSystemComponentComparison.targetId == 0
        assert defaultIncompatibleSystemComponentComparison.targetClassUuid == ""
        assert defaultIncompatibleSystemComponentComparison.targetClassName == ""
        assert defaultIncompatibleSystemComponentComparison.targetClassId == 0
        assert defaultIncompatibleSystemComponentComparison.targetClassCode == 0
        assert defaultIncompatibleSystemComponentComparison.eventType == "systemComponentComparisonError"
        assert defaultIncompatibleSystemComponentComparison.event == "incompatible system component comparison"
        assert defaultIncompatibleSystemComponentComparison.eventCode == 422
        assert defaultIncompatibleSystemComponentComparison.eventLevel == 2
        assert defaultIncompatibleSystemComponentComparison.classType == "IncompatibleSystemComponentComparison"
        assert defaultIncompatibleSystemComponentComparison.className == "IncompatibleSystemComponentComparison"
        assert defaultIncompatibleSystemComponentComparison.isConform == True

        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(SystemComponentError):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(SystemComponentEvent):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleSystemComponentComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleSystemComponentComparison

        for attributeName, badValue in [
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
                IncompatibleSystemComponentComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleSystemComponentComparison.to_dict()
        createdIncompatibleSystemComponentComparison = IncompatibleSystemComponentComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleSystemComponentComparison, IncompatibleSystemComponentComparison)
        assert createdIncompatibleSystemComponentComparison == self.incompatibleSystemComponentComparison
        assert createdIncompatibleSystemComponentComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleSystemComponentComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComponentComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleSystemComponentComparison = IncompatibleSystemComponentComparison.__init_from_json__(self.incompatibleSystemComponentComparison.to_json())
        assert isinstance(createdIncompatibleSystemComponentComparison, IncompatibleSystemComponentComparison)
        assert createdIncompatibleSystemComponentComparison == self.incompatibleSystemComponentComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemComponentComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComponentComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleSystemComponentComparison = IncompatibleSystemComponentComparison.__init_from_bytes__(self.incompatibleSystemComponentComparison.to_bytes())
        assert isinstance(createdIncompatibleSystemComponentComparison, IncompatibleSystemComponentComparison)
        assert createdIncompatibleSystemComponentComparison == self.incompatibleSystemComponentComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemComponentComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComponentComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.incompatibleSystemComponentComparison, attributeName, newValue)
            assert getattr(self.incompatibleSystemComponentComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleSystemComponentComparison, attributeName, badValue)
            assert getattr(self.incompatibleSystemComponentComparison, attributeName) == newValue

            self.incompatibleSystemComponentComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleSystemComponentComparison, attributeName, newValue)
            self.incompatibleSystemComponentComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleSystemComponentComparison.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.incompatibleSystemComponentComparison, attributeName)
            setattr(self.incompatibleSystemComponentComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleSystemComponentComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleSystemComponentComparison.check_attributes_conformity() == False
            assert self.incompatibleSystemComponentComparison.isConform == False
            assert str(self.incompatibleSystemComponentComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleSystemComponentComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleSystemComponentComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleSystemComponentComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleSystemComponentComparison.set_target_from_instance(source) == True
        assert self.incompatibleSystemComponentComparison.targetId == 55
        assert self.incompatibleSystemComponentComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemComponentComparison.targetClassName == source.className
        assert self.incompatibleSystemComponentComparison.targetClassId == 12
        assert self.incompatibleSystemComponentComparison.targetClassCode == 0x120
        assert self.incompatibleSystemComponentComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemComponentComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemComponentComparison.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.incompatibleSystemComponentComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleSystemComponentComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleSystemComponentComparison.set_target_from_instance(source) == False

        self.incompatibleSystemComponentComparison.lock()
        assert self.incompatibleSystemComponentComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.incompatibleSystemComponentComparison.set_target_from_component(source) == True
        assert self.incompatibleSystemComponentComparison.targetId == 55
        assert self.incompatibleSystemComponentComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemComponentComparison.targetClassName == source.className
        assert self.incompatibleSystemComponentComparison.targetClassId == 12
        assert self.incompatibleSystemComponentComparison.targetClassCode == 0x120
        assert self.incompatibleSystemComponentComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemComponentComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemComponentComparison.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.incompatibleSystemComponentComparison.set_target_from_component(badSource) == False
        assert self.incompatibleSystemComponentComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleSystemComponentComparison.set_target_from_component(source) == False

        self.incompatibleSystemComponentComparison.lock()
        assert self.incompatibleSystemComponentComparison.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleSystemComponentComparison.update({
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
        assert self.incompatibleSystemComponentComparison.comparedId == 51
        assert self.incompatibleSystemComponentComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleSystemComponentComparison.comparedClassName == "NewCompared"
        assert self.incompatibleSystemComponentComparison.comparedClassId == 15
        assert self.incompatibleSystemComponentComparison.comparedClassCode == 321
        assert self.incompatibleSystemComponentComparison.targetComponentName == "new component"
        assert self.incompatibleSystemComponentComparison.targetComponentType == "soundCard"
        assert self.incompatibleSystemComponentComparison.targetSystemId == 8
        assert self.incompatibleSystemComponentComparison.targetId == 43
        assert self.incompatibleSystemComponentComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleSystemComponentComparison.targetClassName == "NewTarget"
        assert self.incompatibleSystemComponentComparison.targetClassId == 11
        assert self.incompatibleSystemComponentComparison.targetClassCode == 257
        assert self.incompatibleSystemComponentComparison.description == "updated"

        assert self.incompatibleSystemComponentComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleSystemComponentComparison.update("not_a_dict") == False
        assert self.incompatibleSystemComponentComparison.update({"readOnly": True}) == True
        assert self.incompatibleSystemComponentComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleSystemComponentComparison.to_dict()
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
        assert data["checksum"] == self.incompatibleSystemComponentComparison.checksum
        assert "checksum" not in self.incompatibleSystemComponentComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleSystemComponentComparison(readOnly=False)
        assert target.from_dict(self.incompatibleSystemComponentComparison.to_dict()) == True
        assert target == self.incompatibleSystemComponentComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleSystemComponentComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleSystemComponentComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleSystemComponentComparison)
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
        assert self.incompatibleSystemComponentComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleSystemComponentComparison.uuid == "restored-uuid"
        assert self.incompatibleSystemComponentComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleSystemComponentComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleSystemComponentComparison.checksum
        assert self.incompatibleSystemComponentComparison.restore_identity({}) == False
        assert self.incompatibleSystemComponentComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleSystemComponentComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleSystemComponentComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleSystemComponentComparison.clone()
            assert clone.uuid != self.incompatibleSystemComponentComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleSystemComponentComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleSystemComponentComparison = self.build_incompatibleSystemComponentComparison(readOnly=True)
        assert lockedIncompatibleSystemComponentComparison.unlock() == True
        assert lockedIncompatibleSystemComponentComparison.instanceVersion == 2
        assert lockedIncompatibleSystemComponentComparison.unlock() == False
        assert lockedIncompatibleSystemComponentComparison.instanceVersion == 2
