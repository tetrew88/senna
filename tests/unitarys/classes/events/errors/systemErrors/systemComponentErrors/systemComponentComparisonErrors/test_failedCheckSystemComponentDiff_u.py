"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentDiff import *

class Test_failedCheckSystemComponentDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentDiff

            attribute:
                failedCheckSystemComponentDiff: class to test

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

    def build_failedCheckSystemComponentDiff(self, readOnly: bool = False):
        return FailedCheckSystemComponentDiff(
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
            eventType="failedCheckSystemComponentDiff",
            event="failed check system component diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentDiff",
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
            self.failedCheckSystemComponentDiff = self.build_failedCheckSystemComponentDiff()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemComponentDiff, FailedCheckSystemComponentDiff)
        assert isinstance(self.failedCheckSystemComponentDiff, SystemComponentComparisonError)
        assert isinstance(self.failedCheckSystemComponentDiff, SystemComponentError)
        assert isinstance(self.failedCheckSystemComponentDiff, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemComponentDiff, ClassComparisonError)
        assert isinstance(self.failedCheckSystemComponentDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemComponentDiff, ClassError)
        assert isinstance(self.failedCheckSystemComponentDiff, ClassEvent)
        assert isinstance(self.failedCheckSystemComponentDiff, Error)
        assert isinstance(self.failedCheckSystemComponentDiff, Event)
        assert isinstance(self.failedCheckSystemComponentDiff, MainClass)
        assert isinstance(self.failedCheckSystemComponentDiff, Exception)

        assert self.failedCheckSystemComponentDiff.id == 1
        assert self.failedCheckSystemComponentDiff.comparedId == 50
        assert self.failedCheckSystemComponentDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemComponentDiff.comparedClassName == "TestCompared"
        assert self.failedCheckSystemComponentDiff.comparedClassId == 14
        assert self.failedCheckSystemComponentDiff.comparedClassCode == 320
        assert self.failedCheckSystemComponentDiff.targetComponentName == "test component"
        assert self.failedCheckSystemComponentDiff.targetComponentType == "graphicCard"
        assert self.failedCheckSystemComponentDiff.targetSystemId == 7
        assert self.failedCheckSystemComponentDiff.targetId == 42
        assert self.failedCheckSystemComponentDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemComponentDiff.targetClassName == "TestTarget"
        assert self.failedCheckSystemComponentDiff.targetClassId == 10
        assert self.failedCheckSystemComponentDiff.targetClassCode == 256
        assert self.failedCheckSystemComponentDiff.eventType == "failedCheckSystemComponentDiff"
        assert self.failedCheckSystemComponentDiff.event == "failed check system component diff"
        assert self.failedCheckSystemComponentDiff.classType == "FailedCheckSystemComponentDiff"
        assert self.failedCheckSystemComponentDiff.className == "FailedCheckSystemComponentDiff"
        assert self.failedCheckSystemComponentDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemComponentDiff = FailedCheckSystemComponentDiff()
        assert defaultFailedCheckSystemComponentDiff.id == 0
        assert defaultFailedCheckSystemComponentDiff.readOnly == True
        assert defaultFailedCheckSystemComponentDiff.comparedId == 0
        assert defaultFailedCheckSystemComponentDiff.comparedClassUuid == ""
        assert defaultFailedCheckSystemComponentDiff.comparedClassName == ""
        assert defaultFailedCheckSystemComponentDiff.comparedClassId == 0
        assert defaultFailedCheckSystemComponentDiff.comparedClassCode == 0
        assert defaultFailedCheckSystemComponentDiff.targetComponentName == ""
        assert defaultFailedCheckSystemComponentDiff.targetComponentType == ""
        assert defaultFailedCheckSystemComponentDiff.targetSystemId == 0
        assert defaultFailedCheckSystemComponentDiff.targetId == 0
        assert defaultFailedCheckSystemComponentDiff.targetClassUuid == ""
        assert defaultFailedCheckSystemComponentDiff.targetClassName == ""
        assert defaultFailedCheckSystemComponentDiff.targetClassId == 0
        assert defaultFailedCheckSystemComponentDiff.targetClassCode == 0
        assert defaultFailedCheckSystemComponentDiff.eventType == "systemComponentComparisonError"
        assert defaultFailedCheckSystemComponentDiff.event == "failed check system component diff"
        assert defaultFailedCheckSystemComponentDiff.eventCode == 500
        assert defaultFailedCheckSystemComponentDiff.eventLevel == 2
        assert defaultFailedCheckSystemComponentDiff.classType == "FailedCheckSystemComponentDiff"
        assert defaultFailedCheckSystemComponentDiff.className == "FailedCheckSystemComponentDiff"
        assert defaultFailedCheckSystemComponentDiff.isConform == True

        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemComponentDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemComponentDiff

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
                FailedCheckSystemComponentDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemComponentDiff.to_dict()
        createdFailedCheckSystemComponentDiff = FailedCheckSystemComponentDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemComponentDiff, FailedCheckSystemComponentDiff)
        assert createdFailedCheckSystemComponentDiff == self.failedCheckSystemComponentDiff
        assert createdFailedCheckSystemComponentDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemComponentDiff = FailedCheckSystemComponentDiff.__init_from_json__(self.failedCheckSystemComponentDiff.to_json())
        assert isinstance(createdFailedCheckSystemComponentDiff, FailedCheckSystemComponentDiff)
        assert createdFailedCheckSystemComponentDiff == self.failedCheckSystemComponentDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemComponentDiff = FailedCheckSystemComponentDiff.__init_from_bytes__(self.failedCheckSystemComponentDiff.to_bytes())
        assert isinstance(createdFailedCheckSystemComponentDiff, FailedCheckSystemComponentDiff)
        assert createdFailedCheckSystemComponentDiff == self.failedCheckSystemComponentDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemComponentDiff, attributeName, newValue)
            assert getattr(self.failedCheckSystemComponentDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemComponentDiff, attributeName, badValue)
            assert getattr(self.failedCheckSystemComponentDiff, attributeName) == newValue

            self.failedCheckSystemComponentDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemComponentDiff, attributeName, newValue)
            self.failedCheckSystemComponentDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemComponentDiff.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemComponentDiff, attributeName)
            setattr(self.failedCheckSystemComponentDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemComponentDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemComponentDiff.check_attributes_conformity() == False
            assert self.failedCheckSystemComponentDiff.isConform == False
            assert str(self.failedCheckSystemComponentDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemComponentDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemComponentDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemComponentDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentDiff.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentDiff.targetId == 55
        assert self.failedCheckSystemComponentDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentDiff.targetClassName == source.className
        assert self.failedCheckSystemComponentDiff.targetClassId == 12
        assert self.failedCheckSystemComponentDiff.targetClassCode == 0x120
        assert self.failedCheckSystemComponentDiff.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentDiff.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentDiff.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemComponentDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentDiff.set_target_from_instance(source) == False

        self.failedCheckSystemComponentDiff.lock()
        assert self.failedCheckSystemComponentDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentDiff.set_target_from_component(source) == True
        assert self.failedCheckSystemComponentDiff.targetId == 55
        assert self.failedCheckSystemComponentDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentDiff.targetClassName == source.className
        assert self.failedCheckSystemComponentDiff.targetClassId == 12
        assert self.failedCheckSystemComponentDiff.targetClassCode == 0x120
        assert self.failedCheckSystemComponentDiff.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentDiff.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentDiff.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentDiff.set_target_from_component(badSource) == False
        assert self.failedCheckSystemComponentDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentDiff.set_target_from_component(source) == False

        self.failedCheckSystemComponentDiff.lock()
        assert self.failedCheckSystemComponentDiff.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemComponentDiff.update({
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
        assert self.failedCheckSystemComponentDiff.comparedId == 51
        assert self.failedCheckSystemComponentDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemComponentDiff.comparedClassName == "NewCompared"
        assert self.failedCheckSystemComponentDiff.comparedClassId == 15
        assert self.failedCheckSystemComponentDiff.comparedClassCode == 321
        assert self.failedCheckSystemComponentDiff.targetComponentName == "new component"
        assert self.failedCheckSystemComponentDiff.targetComponentType == "soundCard"
        assert self.failedCheckSystemComponentDiff.targetSystemId == 8
        assert self.failedCheckSystemComponentDiff.targetId == 43
        assert self.failedCheckSystemComponentDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemComponentDiff.targetClassName == "NewTarget"
        assert self.failedCheckSystemComponentDiff.targetClassId == 11
        assert self.failedCheckSystemComponentDiff.targetClassCode == 257
        assert self.failedCheckSystemComponentDiff.description == "updated"

        assert self.failedCheckSystemComponentDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemComponentDiff.update("not_a_dict") == False
        assert self.failedCheckSystemComponentDiff.update({"readOnly": True}) == True
        assert self.failedCheckSystemComponentDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemComponentDiff.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemComponentDiff.checksum
        assert "checksum" not in self.failedCheckSystemComponentDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemComponentDiff(readOnly=False)
        assert target.from_dict(self.failedCheckSystemComponentDiff.to_dict()) == True
        assert target == self.failedCheckSystemComponentDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemComponentDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemComponentDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemComponentDiff)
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
        assert self.failedCheckSystemComponentDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemComponentDiff.uuid == "restored-uuid"
        assert self.failedCheckSystemComponentDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemComponentDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemComponentDiff.checksum
        assert self.failedCheckSystemComponentDiff.restore_identity({}) == False
        assert self.failedCheckSystemComponentDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemComponentDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemComponentDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemComponentDiff.clone()
            assert clone.uuid != self.failedCheckSystemComponentDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemComponentDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemComponentDiff = self.build_failedCheckSystemComponentDiff(readOnly=True)
        assert lockedFailedCheckSystemComponentDiff.unlock() == True
        assert lockedFailedCheckSystemComponentDiff.instanceVersion == 2
        assert lockedFailedCheckSystemComponentDiff.unlock() == False
        assert lockedFailedCheckSystemComponentDiff.instanceVersion == 2
