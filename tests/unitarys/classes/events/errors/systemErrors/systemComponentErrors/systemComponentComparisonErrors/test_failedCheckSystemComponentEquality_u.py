"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *

class Test_failedCheckSystemComponentEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentEquality

            attribute:
                failedCheckSystemComponentEquality: class to test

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

    def build_failedCheckSystemComponentEquality(self, readOnly: bool = False):
        return FailedCheckSystemComponentEquality(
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
            eventType="failedCheckSystemComponentEquality",
            event="failed check system component equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentEquality",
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
            self.failedCheckSystemComponentEquality = self.build_failedCheckSystemComponentEquality()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemComponentEquality, FailedCheckSystemComponentEquality)
        assert isinstance(self.failedCheckSystemComponentEquality, SystemComponentComparisonError)
        assert isinstance(self.failedCheckSystemComponentEquality, SystemComponentError)
        assert isinstance(self.failedCheckSystemComponentEquality, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemComponentEquality, ClassComparisonError)
        assert isinstance(self.failedCheckSystemComponentEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemComponentEquality, ClassError)
        assert isinstance(self.failedCheckSystemComponentEquality, ClassEvent)
        assert isinstance(self.failedCheckSystemComponentEquality, Error)
        assert isinstance(self.failedCheckSystemComponentEquality, Event)
        assert isinstance(self.failedCheckSystemComponentEquality, MainClass)
        assert isinstance(self.failedCheckSystemComponentEquality, Exception)

        assert self.failedCheckSystemComponentEquality.id == 1
        assert self.failedCheckSystemComponentEquality.comparedId == 50
        assert self.failedCheckSystemComponentEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemComponentEquality.comparedClassName == "TestCompared"
        assert self.failedCheckSystemComponentEquality.comparedClassId == 14
        assert self.failedCheckSystemComponentEquality.comparedClassCode == 320
        assert self.failedCheckSystemComponentEquality.targetComponentName == "test component"
        assert self.failedCheckSystemComponentEquality.targetComponentType == "graphicCard"
        assert self.failedCheckSystemComponentEquality.targetSystemId == 7
        assert self.failedCheckSystemComponentEquality.targetId == 42
        assert self.failedCheckSystemComponentEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemComponentEquality.targetClassName == "TestTarget"
        assert self.failedCheckSystemComponentEquality.targetClassId == 10
        assert self.failedCheckSystemComponentEquality.targetClassCode == 256
        assert self.failedCheckSystemComponentEquality.eventType == "failedCheckSystemComponentEquality"
        assert self.failedCheckSystemComponentEquality.event == "failed check system component equality"
        assert self.failedCheckSystemComponentEquality.classType == "FailedCheckSystemComponentEquality"
        assert self.failedCheckSystemComponentEquality.className == "FailedCheckSystemComponentEquality"
        assert self.failedCheckSystemComponentEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemComponentEquality = FailedCheckSystemComponentEquality()
        assert defaultFailedCheckSystemComponentEquality.id == 0
        assert defaultFailedCheckSystemComponentEquality.readOnly == True
        assert defaultFailedCheckSystemComponentEquality.comparedId == 0
        assert defaultFailedCheckSystemComponentEquality.comparedClassUuid == ""
        assert defaultFailedCheckSystemComponentEquality.comparedClassName == ""
        assert defaultFailedCheckSystemComponentEquality.comparedClassId == 0
        assert defaultFailedCheckSystemComponentEquality.comparedClassCode == 0
        assert defaultFailedCheckSystemComponentEquality.targetComponentName == ""
        assert defaultFailedCheckSystemComponentEquality.targetComponentType == ""
        assert defaultFailedCheckSystemComponentEquality.targetSystemId == 0
        assert defaultFailedCheckSystemComponentEquality.targetId == 0
        assert defaultFailedCheckSystemComponentEquality.targetClassUuid == ""
        assert defaultFailedCheckSystemComponentEquality.targetClassName == ""
        assert defaultFailedCheckSystemComponentEquality.targetClassId == 0
        assert defaultFailedCheckSystemComponentEquality.targetClassCode == 0
        assert defaultFailedCheckSystemComponentEquality.eventType == "systemComponentComparisonError"
        assert defaultFailedCheckSystemComponentEquality.event == "failed check system component equality"
        assert defaultFailedCheckSystemComponentEquality.eventCode == 500
        assert defaultFailedCheckSystemComponentEquality.eventLevel == 2
        assert defaultFailedCheckSystemComponentEquality.classType == "FailedCheckSystemComponentEquality"
        assert defaultFailedCheckSystemComponentEquality.className == "FailedCheckSystemComponentEquality"
        assert defaultFailedCheckSystemComponentEquality.isConform == True

        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemComponentEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemComponentEquality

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
                FailedCheckSystemComponentEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemComponentEquality.to_dict()
        createdFailedCheckSystemComponentEquality = FailedCheckSystemComponentEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemComponentEquality, FailedCheckSystemComponentEquality)
        assert createdFailedCheckSystemComponentEquality == self.failedCheckSystemComponentEquality
        assert createdFailedCheckSystemComponentEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemComponentEquality = FailedCheckSystemComponentEquality.__init_from_json__(self.failedCheckSystemComponentEquality.to_json())
        assert isinstance(createdFailedCheckSystemComponentEquality, FailedCheckSystemComponentEquality)
        assert createdFailedCheckSystemComponentEquality == self.failedCheckSystemComponentEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemComponentEquality = FailedCheckSystemComponentEquality.__init_from_bytes__(self.failedCheckSystemComponentEquality.to_bytes())
        assert isinstance(createdFailedCheckSystemComponentEquality, FailedCheckSystemComponentEquality)
        assert createdFailedCheckSystemComponentEquality == self.failedCheckSystemComponentEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemComponentEquality, attributeName, newValue)
            assert getattr(self.failedCheckSystemComponentEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemComponentEquality, attributeName, badValue)
            assert getattr(self.failedCheckSystemComponentEquality, attributeName) == newValue

            self.failedCheckSystemComponentEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemComponentEquality, attributeName, newValue)
            self.failedCheckSystemComponentEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemComponentEquality.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemComponentEquality, attributeName)
            setattr(self.failedCheckSystemComponentEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemComponentEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemComponentEquality.check_attributes_conformity() == False
            assert self.failedCheckSystemComponentEquality.isConform == False
            assert str(self.failedCheckSystemComponentEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemComponentEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemComponentEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemComponentEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentEquality.targetId == 55
        assert self.failedCheckSystemComponentEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentEquality.targetClassName == source.className
        assert self.failedCheckSystemComponentEquality.targetClassId == 12
        assert self.failedCheckSystemComponentEquality.targetClassCode == 0x120
        assert self.failedCheckSystemComponentEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentEquality.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemComponentEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(source) == False

        self.failedCheckSystemComponentEquality.lock()
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentEquality.set_target_from_component(source) == True
        assert self.failedCheckSystemComponentEquality.targetId == 55
        assert self.failedCheckSystemComponentEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentEquality.targetClassName == source.className
        assert self.failedCheckSystemComponentEquality.targetClassId == 12
        assert self.failedCheckSystemComponentEquality.targetClassCode == 0x120
        assert self.failedCheckSystemComponentEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentEquality.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentEquality.set_target_from_component(badSource) == False
        assert self.failedCheckSystemComponentEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentEquality.set_target_from_component(source) == False

        self.failedCheckSystemComponentEquality.lock()
        assert self.failedCheckSystemComponentEquality.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemComponentEquality.update({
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
        assert self.failedCheckSystemComponentEquality.comparedId == 51
        assert self.failedCheckSystemComponentEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemComponentEquality.comparedClassName == "NewCompared"
        assert self.failedCheckSystemComponentEquality.comparedClassId == 15
        assert self.failedCheckSystemComponentEquality.comparedClassCode == 321
        assert self.failedCheckSystemComponentEquality.targetComponentName == "new component"
        assert self.failedCheckSystemComponentEquality.targetComponentType == "soundCard"
        assert self.failedCheckSystemComponentEquality.targetSystemId == 8
        assert self.failedCheckSystemComponentEquality.targetId == 43
        assert self.failedCheckSystemComponentEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemComponentEquality.targetClassName == "NewTarget"
        assert self.failedCheckSystemComponentEquality.targetClassId == 11
        assert self.failedCheckSystemComponentEquality.targetClassCode == 257
        assert self.failedCheckSystemComponentEquality.description == "updated"

        assert self.failedCheckSystemComponentEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemComponentEquality.update("not_a_dict") == False
        assert self.failedCheckSystemComponentEquality.update({"readOnly": True}) == True
        assert self.failedCheckSystemComponentEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemComponentEquality.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemComponentEquality.checksum
        assert "checksum" not in self.failedCheckSystemComponentEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemComponentEquality(readOnly=False)
        assert target.from_dict(self.failedCheckSystemComponentEquality.to_dict()) == True
        assert target == self.failedCheckSystemComponentEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemComponentEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemComponentEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemComponentEquality)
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
        assert self.failedCheckSystemComponentEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemComponentEquality.uuid == "restored-uuid"
        assert self.failedCheckSystemComponentEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemComponentEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemComponentEquality.checksum
        assert self.failedCheckSystemComponentEquality.restore_identity({}) == False
        assert self.failedCheckSystemComponentEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemComponentEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemComponentEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemComponentEquality.clone()
            assert clone.uuid != self.failedCheckSystemComponentEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemComponentEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemComponentEquality = self.build_failedCheckSystemComponentEquality(readOnly=True)
        assert lockedFailedCheckSystemComponentEquality.unlock() == True
        assert lockedFailedCheckSystemComponentEquality.instanceVersion == 2
        assert lockedFailedCheckSystemComponentEquality.unlock() == False
        assert lockedFailedCheckSystemComponentEquality.instanceVersion == 2
