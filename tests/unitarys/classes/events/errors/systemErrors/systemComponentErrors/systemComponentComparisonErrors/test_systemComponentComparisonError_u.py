"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.systemComponentComparisonError import *

class Test_systemComponentComparisonError_u(unittest.TestCase):
    """
        testing class of the SystemComponentComparisonError

            attribute:
                systemComponentComparisonError: class to test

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

    def build_systemComponentComparisonError(self, readOnly: bool = False):
        return SystemComponentComparisonError(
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
            eventType="systemComponentComparisonError",
            event="system component comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentComparisonError",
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
            self.systemComponentComparisonError = self.build_systemComponentComparisonError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentComparisonError, SystemComponentComparisonError)
        assert isinstance(self.systemComponentComparisonError, SystemComponentError)
        assert isinstance(self.systemComponentComparisonError, SystemComponentEvent)
        assert isinstance(self.systemComponentComparisonError, ClassComparisonError)
        assert isinstance(self.systemComponentComparisonError, ClassComparisonEvent)
        assert isinstance(self.systemComponentComparisonError, ClassError)
        assert isinstance(self.systemComponentComparisonError, ClassEvent)
        assert isinstance(self.systemComponentComparisonError, Error)
        assert isinstance(self.systemComponentComparisonError, Event)
        assert isinstance(self.systemComponentComparisonError, MainClass)
        assert isinstance(self.systemComponentComparisonError, Exception)

        assert self.systemComponentComparisonError.id == 1
        assert self.systemComponentComparisonError.comparedId == 50
        assert self.systemComponentComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.systemComponentComparisonError.comparedClassName == "TestCompared"
        assert self.systemComponentComparisonError.comparedClassId == 14
        assert self.systemComponentComparisonError.comparedClassCode == 320
        assert self.systemComponentComparisonError.targetComponentName == "test component"
        assert self.systemComponentComparisonError.targetComponentType == "graphicCard"
        assert self.systemComponentComparisonError.targetSystemId == 7
        assert self.systemComponentComparisonError.targetId == 42
        assert self.systemComponentComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentComparisonError.targetClassName == "TestTarget"
        assert self.systemComponentComparisonError.targetClassId == 10
        assert self.systemComponentComparisonError.targetClassCode == 256
        assert self.systemComponentComparisonError.eventType == "systemComponentComparisonError"
        assert self.systemComponentComparisonError.event == "system component comparison error"
        assert self.systemComponentComparisonError.classType == "SystemComponentComparisonError"
        assert self.systemComponentComparisonError.className == "SystemComponentComparisonError"
        assert self.systemComponentComparisonError.isConform == True

    def test_creation(self):
        defaultSystemComponentComparisonError = SystemComponentComparisonError()
        assert defaultSystemComponentComparisonError.id == 0
        assert defaultSystemComponentComparisonError.readOnly == True
        assert defaultSystemComponentComparisonError.comparedId == 0
        assert defaultSystemComponentComparisonError.comparedClassUuid == ""
        assert defaultSystemComponentComparisonError.comparedClassName == ""
        assert defaultSystemComponentComparisonError.comparedClassId == 0
        assert defaultSystemComponentComparisonError.comparedClassCode == 0
        assert defaultSystemComponentComparisonError.targetComponentName == ""
        assert defaultSystemComponentComparisonError.targetComponentType == ""
        assert defaultSystemComponentComparisonError.targetSystemId == 0
        assert defaultSystemComponentComparisonError.targetId == 0
        assert defaultSystemComponentComparisonError.targetClassUuid == ""
        assert defaultSystemComponentComparisonError.targetClassName == ""
        assert defaultSystemComponentComparisonError.targetClassId == 0
        assert defaultSystemComponentComparisonError.targetClassCode == 0
        assert defaultSystemComponentComparisonError.eventType == "systemComponentComparisonError"
        assert defaultSystemComponentComparisonError.event == "system component comparison error"
        assert defaultSystemComponentComparisonError.eventCode == 500
        assert defaultSystemComponentComparisonError.eventLevel == 2
        assert defaultSystemComponentComparisonError.classType == "SystemComponentComparisonError"
        assert defaultSystemComponentComparisonError.className == "SystemComponentComparisonError"
        assert defaultSystemComponentComparisonError.isConform == True

        with self.assertRaises(SystemComponentComparisonError):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(ClassError):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(Error):
            raise defaultSystemComponentComparisonError
        with self.assertRaises(Event):
            raise defaultSystemComponentComparisonError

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
                SystemComponentComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentComparisonError.to_dict()
        createdSystemComponentComparisonError = SystemComponentComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentComparisonError, SystemComponentComparisonError)
        assert createdSystemComponentComparisonError == self.systemComponentComparisonError
        assert createdSystemComponentComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentComparisonError = SystemComponentComparisonError.__init_from_json__(self.systemComponentComparisonError.to_json())
        assert isinstance(createdSystemComponentComparisonError, SystemComponentComparisonError)
        assert createdSystemComponentComparisonError == self.systemComponentComparisonError

        with self.assertRaises(TypeError):
            SystemComponentComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentComparisonError = SystemComponentComparisonError.__init_from_bytes__(self.systemComponentComparisonError.to_bytes())
        assert isinstance(createdSystemComponentComparisonError, SystemComponentComparisonError)
        assert createdSystemComponentComparisonError == self.systemComponentComparisonError

        with self.assertRaises(TypeError):
            SystemComponentComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentComparisonError, attributeName, newValue)
            assert getattr(self.systemComponentComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentComparisonError, attributeName, badValue)
            assert getattr(self.systemComponentComparisonError, attributeName) == newValue

            self.systemComponentComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentComparisonError, attributeName, newValue)
            self.systemComponentComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentComparisonError.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentComparisonError, attributeName)
            setattr(self.systemComponentComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentComparisonError.check_attributes_conformity() == False
            assert self.systemComponentComparisonError.isConform == False
            assert str(self.systemComponentComparisonError) == NOT_CONFORM_TEXT

            setattr(self.systemComponentComparisonError, f"_{attributeName}", value)
            assert getattr(self.systemComponentComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentComparisonError.set_target_from_instance(source) == True
        assert self.systemComponentComparisonError.targetId == 55
        assert self.systemComponentComparisonError.targetClassUuid == source.uuid
        assert self.systemComponentComparisonError.targetClassName == source.className
        assert self.systemComponentComparisonError.targetClassId == 12
        assert self.systemComponentComparisonError.targetClassCode == 0x120
        assert self.systemComponentComparisonError.targetComponentName == source.componentName
        assert self.systemComponentComparisonError.targetComponentType == source.componentType
        assert self.systemComponentComparisonError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentComparisonError.set_target_from_instance(badSource) == False
        assert self.systemComponentComparisonError.targetId == 55

        source._componentName = 123
        assert self.systemComponentComparisonError.set_target_from_instance(source) == False

        self.systemComponentComparisonError.lock()
        assert self.systemComponentComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentComparisonError.set_target_from_component(source) == True
        assert self.systemComponentComparisonError.targetId == 55
        assert self.systemComponentComparisonError.targetClassUuid == source.uuid
        assert self.systemComponentComparisonError.targetClassName == source.className
        assert self.systemComponentComparisonError.targetClassId == 12
        assert self.systemComponentComparisonError.targetClassCode == 0x120
        assert self.systemComponentComparisonError.targetComponentName == source.componentName
        assert self.systemComponentComparisonError.targetComponentType == source.componentType
        assert self.systemComponentComparisonError.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentComparisonError.set_target_from_component(badSource) == False
        assert self.systemComponentComparisonError.targetId == 55

        source._componentName = 123
        assert self.systemComponentComparisonError.set_target_from_component(source) == False

        self.systemComponentComparisonError.lock()
        assert self.systemComponentComparisonError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentComparisonError.update({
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
        assert self.systemComponentComparisonError.comparedId == 51
        assert self.systemComponentComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.systemComponentComparisonError.comparedClassName == "NewCompared"
        assert self.systemComponentComparisonError.comparedClassId == 15
        assert self.systemComponentComparisonError.comparedClassCode == 321
        assert self.systemComponentComparisonError.targetComponentName == "new component"
        assert self.systemComponentComparisonError.targetComponentType == "soundCard"
        assert self.systemComponentComparisonError.targetSystemId == 8
        assert self.systemComponentComparisonError.targetId == 43
        assert self.systemComponentComparisonError.targetClassUuid == "new-target-uuid"
        assert self.systemComponentComparisonError.targetClassName == "NewTarget"
        assert self.systemComponentComparisonError.targetClassId == 11
        assert self.systemComponentComparisonError.targetClassCode == 257
        assert self.systemComponentComparisonError.description == "updated"

        assert self.systemComponentComparisonError.update({"unknownKey": 1}) == False
        assert self.systemComponentComparisonError.update("not_a_dict") == False
        assert self.systemComponentComparisonError.update({"readOnly": True}) == True
        assert self.systemComponentComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentComparisonError.to_dict()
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
        assert data["checksum"] == self.systemComponentComparisonError.checksum
        assert "checksum" not in self.systemComponentComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentComparisonError(readOnly=False)
        assert target.from_dict(self.systemComponentComparisonError.to_dict()) == True
        assert target == self.systemComponentComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentComparisonError)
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
        assert self.systemComponentComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentComparisonError.uuid == "restored-uuid"
        assert self.systemComponentComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentComparisonError.checksum
        assert self.systemComponentComparisonError.restore_identity({}) == False
        assert self.systemComponentComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentComparisonError.clone()
            assert clone.uuid != self.systemComponentComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentComparisonError = self.build_systemComponentComparisonError(readOnly=True)
        assert lockedSystemComponentComparisonError.unlock() == True
        assert lockedSystemComponentComparisonError.instanceVersion == 2
        assert lockedSystemComponentComparisonError.unlock() == False
        assert lockedSystemComponentComparisonError.instanceVersion == 2
