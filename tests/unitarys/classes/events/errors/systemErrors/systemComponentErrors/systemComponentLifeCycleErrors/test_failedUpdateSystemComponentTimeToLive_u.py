"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponentTimeToLive import *

class Test_failedUpdateSystemComponentTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentTimeToLive

            attribute:
                failedUpdateSystemComponentTimeToLive: class to test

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

    def build_failedUpdateSystemComponentTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemComponentTimeToLive(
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
            eventType="failedUpdateSystemComponentTimeToLive",
            event="failed update system component time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentTimeToLive",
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
            self.failedUpdateSystemComponentTimeToLive = self.build_failedUpdateSystemComponentTimeToLive()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, ClassError)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, Error)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, Event)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, MainClass)
        assert isinstance(self.failedUpdateSystemComponentTimeToLive, Exception)

        assert self.failedUpdateSystemComponentTimeToLive.id == 1
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentTimeToLive.targetSystemId == 7
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 42
        assert self.failedUpdateSystemComponentTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentTimeToLive.targetClassId == 10
        assert self.failedUpdateSystemComponentTimeToLive.targetClassCode == 256
        assert self.failedUpdateSystemComponentTimeToLive.eventType == "failedUpdateSystemComponentTimeToLive"
        assert self.failedUpdateSystemComponentTimeToLive.event == "failed update system component time to live"
        assert self.failedUpdateSystemComponentTimeToLive.classType == "FailedUpdateSystemComponentTimeToLive"
        assert self.failedUpdateSystemComponentTimeToLive.className == "FailedUpdateSystemComponentTimeToLive"
        assert self.failedUpdateSystemComponentTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentTimeToLive = FailedUpdateSystemComponentTimeToLive()
        assert defaultFailedUpdateSystemComponentTimeToLive.id == 0
        assert defaultFailedUpdateSystemComponentTimeToLive.readOnly == True
        assert defaultFailedUpdateSystemComponentTimeToLive.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentTimeToLive.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentTimeToLive.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentTimeToLive.targetId == 0
        assert defaultFailedUpdateSystemComponentTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentTimeToLive.targetClassName == ""
        assert defaultFailedUpdateSystemComponentTimeToLive.targetClassId == 0
        assert defaultFailedUpdateSystemComponentTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentTimeToLive.eventType == "systemComponentLifeCycleError"
        assert defaultFailedUpdateSystemComponentTimeToLive.event == "failed update system component time to live"
        assert defaultFailedUpdateSystemComponentTimeToLive.eventCode == 500
        assert defaultFailedUpdateSystemComponentTimeToLive.eventLevel == 2
        assert defaultFailedUpdateSystemComponentTimeToLive.classType == "FailedUpdateSystemComponentTimeToLive"
        assert defaultFailedUpdateSystemComponentTimeToLive.className == "FailedUpdateSystemComponentTimeToLive"
        assert defaultFailedUpdateSystemComponentTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentTimeToLive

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
                FailedUpdateSystemComponentTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentTimeToLive.to_dict()
        createdFailedUpdateSystemComponentTimeToLive = FailedUpdateSystemComponentTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert createdFailedUpdateSystemComponentTimeToLive == self.failedUpdateSystemComponentTimeToLive
        assert createdFailedUpdateSystemComponentTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentTimeToLive = FailedUpdateSystemComponentTimeToLive.__init_from_json__(self.failedUpdateSystemComponentTimeToLive.to_json())
        assert isinstance(createdFailedUpdateSystemComponentTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert createdFailedUpdateSystemComponentTimeToLive == self.failedUpdateSystemComponentTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentTimeToLive = FailedUpdateSystemComponentTimeToLive.__init_from_bytes__(self.failedUpdateSystemComponentTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert createdFailedUpdateSystemComponentTimeToLive == self.failedUpdateSystemComponentTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateSystemComponentTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentTimeToLive, attributeName) == newValue

            self.failedUpdateSystemComponentTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentTimeToLive, attributeName, newValue)
            self.failedUpdateSystemComponentTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateSystemComponentTimeToLive, attributeName)
            setattr(self.failedUpdateSystemComponentTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentTimeToLive.isConform == False
            assert str(self.failedUpdateSystemComponentTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 55
        assert self.failedUpdateSystemComponentTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemComponentTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemComponentTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentTimeToLive.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentTimeToLive.lock()
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 55
        assert self.failedUpdateSystemComponentTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentTimeToLive.targetClassName == source.className
        assert self.failedUpdateSystemComponentTimeToLive.targetClassId == 12
        assert self.failedUpdateSystemComponentTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentTimeToLive.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentTimeToLive.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_component(source) == False

        self.failedUpdateSystemComponentTimeToLive.lock()
        assert self.failedUpdateSystemComponentTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentTimeToLive.update({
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
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentTimeToLive.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentTimeToLive.targetSystemId == 8
        assert self.failedUpdateSystemComponentTimeToLive.targetId == 43
        assert self.failedUpdateSystemComponentTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentTimeToLive.targetClassId == 11
        assert self.failedUpdateSystemComponentTimeToLive.targetClassCode == 257
        assert self.failedUpdateSystemComponentTimeToLive.description == "updated"

        assert self.failedUpdateSystemComponentTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentTimeToLive.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemComponentTimeToLive.checksum
        assert "checksum" not in self.failedUpdateSystemComponentTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentTimeToLive.to_dict()) == True
        assert target == self.failedUpdateSystemComponentTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentTimeToLive)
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
        assert self.failedUpdateSystemComponentTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentTimeToLive.checksum
        assert self.failedUpdateSystemComponentTimeToLive.restore_identity({}) == False
        assert self.failedUpdateSystemComponentTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentTimeToLive.clone()
            assert clone.uuid != self.failedUpdateSystemComponentTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentTimeToLive = self.build_failedUpdateSystemComponentTimeToLive(readOnly=True)
        assert lockedFailedUpdateSystemComponentTimeToLive.unlock() == True
        assert lockedFailedUpdateSystemComponentTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentTimeToLive.unlock() == False
        assert lockedFailedUpdateSystemComponentTimeToLive.instanceVersion == 2
