"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedResetSystemComponentTimeToLive import *

class Test_failedResetSystemComponentTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetSystemComponentTimeToLive

            attribute:
                failedResetSystemComponentTimeToLive: class to test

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

    def build_failedResetSystemComponentTimeToLive(self, readOnly: bool = False):
        return FailedResetSystemComponentTimeToLive(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedResetSystemComponentTimeToLive",
            event="failed reset system component time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetSystemComponentTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetSystemComponentTimeToLive",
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
            self.failedResetSystemComponentTimeToLive = self.build_failedResetSystemComponentTimeToLive()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetSystemComponentTimeToLive, FailedResetSystemComponentTimeToLive)
        assert isinstance(self.failedResetSystemComponentTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedResetSystemComponentTimeToLive, SystemComponentError)
        assert isinstance(self.failedResetSystemComponentTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedResetSystemComponentTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetSystemComponentTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetSystemComponentTimeToLive, ClassError)
        assert isinstance(self.failedResetSystemComponentTimeToLive, ClassEvent)
        assert isinstance(self.failedResetSystemComponentTimeToLive, Error)
        assert isinstance(self.failedResetSystemComponentTimeToLive, Event)
        assert isinstance(self.failedResetSystemComponentTimeToLive, MainClass)
        assert isinstance(self.failedResetSystemComponentTimeToLive, Exception)

        assert self.failedResetSystemComponentTimeToLive.id == 1
        assert self.failedResetSystemComponentTimeToLive.targetComponentName == "test component"
        assert self.failedResetSystemComponentTimeToLive.targetComponentType == "graphicCard"
        assert self.failedResetSystemComponentTimeToLive.targetSystemId == 7
        assert self.failedResetSystemComponentTimeToLive.targetId == 42
        assert self.failedResetSystemComponentTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetSystemComponentTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetSystemComponentTimeToLive.targetClassId == 10
        assert self.failedResetSystemComponentTimeToLive.targetClassCode == 256
        assert self.failedResetSystemComponentTimeToLive.eventType == "failedResetSystemComponentTimeToLive"
        assert self.failedResetSystemComponentTimeToLive.event == "failed reset system component time to live"
        assert self.failedResetSystemComponentTimeToLive.classType == "FailedResetSystemComponentTimeToLive"
        assert self.failedResetSystemComponentTimeToLive.className == "FailedResetSystemComponentTimeToLive"
        assert self.failedResetSystemComponentTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetSystemComponentTimeToLive = FailedResetSystemComponentTimeToLive()
        assert defaultFailedResetSystemComponentTimeToLive.id == 0
        assert defaultFailedResetSystemComponentTimeToLive.readOnly == True
        assert defaultFailedResetSystemComponentTimeToLive.targetComponentName == ""
        assert defaultFailedResetSystemComponentTimeToLive.targetComponentType == ""
        assert defaultFailedResetSystemComponentTimeToLive.targetSystemId == 0
        assert defaultFailedResetSystemComponentTimeToLive.targetId == 0
        assert defaultFailedResetSystemComponentTimeToLive.targetClassUuid == ""
        assert defaultFailedResetSystemComponentTimeToLive.targetClassName == ""
        assert defaultFailedResetSystemComponentTimeToLive.targetClassId == 0
        assert defaultFailedResetSystemComponentTimeToLive.targetClassCode == 0
        assert defaultFailedResetSystemComponentTimeToLive.eventType == "systemComponentLifeCycleError"
        assert defaultFailedResetSystemComponentTimeToLive.event == "failed reset system component time to live"
        assert defaultFailedResetSystemComponentTimeToLive.eventCode == 500
        assert defaultFailedResetSystemComponentTimeToLive.eventLevel == 2
        assert defaultFailedResetSystemComponentTimeToLive.classType == "FailedResetSystemComponentTimeToLive"
        assert defaultFailedResetSystemComponentTimeToLive.className == "FailedResetSystemComponentTimeToLive"
        assert defaultFailedResetSystemComponentTimeToLive.isConform == True

        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetSystemComponentTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetSystemComponentTimeToLive

        for attributeName, badValue in [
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
                FailedResetSystemComponentTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetSystemComponentTimeToLive.to_dict()
        createdFailedResetSystemComponentTimeToLive = FailedResetSystemComponentTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetSystemComponentTimeToLive, FailedResetSystemComponentTimeToLive)
        assert createdFailedResetSystemComponentTimeToLive == self.failedResetSystemComponentTimeToLive
        assert createdFailedResetSystemComponentTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetSystemComponentTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemComponentTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetSystemComponentTimeToLive = FailedResetSystemComponentTimeToLive.__init_from_json__(self.failedResetSystemComponentTimeToLive.to_json())
        assert isinstance(createdFailedResetSystemComponentTimeToLive, FailedResetSystemComponentTimeToLive)
        assert createdFailedResetSystemComponentTimeToLive == self.failedResetSystemComponentTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemComponentTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemComponentTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetSystemComponentTimeToLive = FailedResetSystemComponentTimeToLive.__init_from_bytes__(self.failedResetSystemComponentTimeToLive.to_bytes())
        assert isinstance(createdFailedResetSystemComponentTimeToLive, FailedResetSystemComponentTimeToLive)
        assert createdFailedResetSystemComponentTimeToLive == self.failedResetSystemComponentTimeToLive

        with self.assertRaises(TypeError):
            FailedResetSystemComponentTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetSystemComponentTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedResetSystemComponentTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetSystemComponentTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetSystemComponentTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetSystemComponentTimeToLive, attributeName) == newValue

            self.failedResetSystemComponentTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetSystemComponentTimeToLive, attributeName, newValue)
            self.failedResetSystemComponentTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetSystemComponentTimeToLive.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedResetSystemComponentTimeToLive, attributeName)
            setattr(self.failedResetSystemComponentTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetSystemComponentTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetSystemComponentTimeToLive.check_attributes_conformity() == False
            assert self.failedResetSystemComponentTimeToLive.isConform == False
            assert str(self.failedResetSystemComponentTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetSystemComponentTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetSystemComponentTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetSystemComponentTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetSystemComponentTimeToLive.targetId == 55
        assert self.failedResetSystemComponentTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemComponentTimeToLive.targetClassName == source.className
        assert self.failedResetSystemComponentTimeToLive.targetClassId == 12
        assert self.failedResetSystemComponentTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemComponentTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemComponentTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemComponentTimeToLive.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetSystemComponentTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(source) == False

        self.failedResetSystemComponentTimeToLive.lock()
        assert self.failedResetSystemComponentTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedResetSystemComponentTimeToLive.set_target_from_component(source) == True
        assert self.failedResetSystemComponentTimeToLive.targetId == 55
        assert self.failedResetSystemComponentTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetSystemComponentTimeToLive.targetClassName == source.className
        assert self.failedResetSystemComponentTimeToLive.targetClassId == 12
        assert self.failedResetSystemComponentTimeToLive.targetClassCode == 0x120
        assert self.failedResetSystemComponentTimeToLive.targetComponentName == source.componentName
        assert self.failedResetSystemComponentTimeToLive.targetComponentType == source.componentType
        assert self.failedResetSystemComponentTimeToLive.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedResetSystemComponentTimeToLive.set_target_from_component(badSource) == False
        assert self.failedResetSystemComponentTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetSystemComponentTimeToLive.set_target_from_component(source) == False

        self.failedResetSystemComponentTimeToLive.lock()
        assert self.failedResetSystemComponentTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetSystemComponentTimeToLive.update({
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
        assert self.failedResetSystemComponentTimeToLive.targetComponentName == "new component"
        assert self.failedResetSystemComponentTimeToLive.targetComponentType == "soundCard"
        assert self.failedResetSystemComponentTimeToLive.targetSystemId == 8
        assert self.failedResetSystemComponentTimeToLive.targetId == 43
        assert self.failedResetSystemComponentTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetSystemComponentTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetSystemComponentTimeToLive.targetClassId == 11
        assert self.failedResetSystemComponentTimeToLive.targetClassCode == 257
        assert self.failedResetSystemComponentTimeToLive.description == "updated"

        assert self.failedResetSystemComponentTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetSystemComponentTimeToLive.update("not_a_dict") == False
        assert self.failedResetSystemComponentTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetSystemComponentTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetSystemComponentTimeToLive.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedResetSystemComponentTimeToLive.checksum
        assert "checksum" not in self.failedResetSystemComponentTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetSystemComponentTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetSystemComponentTimeToLive.to_dict()) == True
        assert target == self.failedResetSystemComponentTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetSystemComponentTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetSystemComponentTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetSystemComponentTimeToLive)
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
        assert self.failedResetSystemComponentTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetSystemComponentTimeToLive.uuid == "restored-uuid"
        assert self.failedResetSystemComponentTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetSystemComponentTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetSystemComponentTimeToLive.checksum
        assert self.failedResetSystemComponentTimeToLive.restore_identity({}) == False
        assert self.failedResetSystemComponentTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetSystemComponentTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetSystemComponentTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetSystemComponentTimeToLive.clone()
            assert clone.uuid != self.failedResetSystemComponentTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetSystemComponentTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetSystemComponentTimeToLive = self.build_failedResetSystemComponentTimeToLive(readOnly=True)
        assert lockedFailedResetSystemComponentTimeToLive.unlock() == True
        assert lockedFailedResetSystemComponentTimeToLive.instanceVersion == 2
        assert lockedFailedResetSystemComponentTimeToLive.unlock() == False
        assert lockedFailedResetSystemComponentTimeToLive.instanceVersion == 2
