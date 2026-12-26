"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedCheckSystemComponentConformity import *

class Test_failedCheckSystemComponentConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentConformity

            attribute:
                failedCheckSystemComponentConformity: class to test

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

    def build_failedCheckSystemComponentConformity(self, readOnly: bool = False):
        return FailedCheckSystemComponentConformity(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemComponentConformity",
            event="failed check system component conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentConformity",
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
            self.failedCheckSystemComponentConformity = self.build_failedCheckSystemComponentConformity()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemComponentConformity, FailedCheckSystemComponentConformity)
        assert isinstance(self.failedCheckSystemComponentConformity, SystemComponentStateError)
        assert isinstance(self.failedCheckSystemComponentConformity, SystemComponentError)
        assert isinstance(self.failedCheckSystemComponentConformity, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemComponentConformity, ClassStateError)
        assert isinstance(self.failedCheckSystemComponentConformity, ClassStateEvent)
        assert isinstance(self.failedCheckSystemComponentConformity, ClassError)
        assert isinstance(self.failedCheckSystemComponentConformity, ClassEvent)
        assert isinstance(self.failedCheckSystemComponentConformity, Error)
        assert isinstance(self.failedCheckSystemComponentConformity, Event)
        assert isinstance(self.failedCheckSystemComponentConformity, MainClass)
        assert isinstance(self.failedCheckSystemComponentConformity, Exception)

        assert self.failedCheckSystemComponentConformity.id == 1
        assert self.failedCheckSystemComponentConformity.stateName == "readOnly"
        assert self.failedCheckSystemComponentConformity.oldState == "False"
        assert self.failedCheckSystemComponentConformity.newState == "True"
        assert self.failedCheckSystemComponentConformity.targetComponentName == "test component"
        assert self.failedCheckSystemComponentConformity.targetComponentType == "graphicCard"
        assert self.failedCheckSystemComponentConformity.targetSystemId == 7
        assert self.failedCheckSystemComponentConformity.targetId == 42
        assert self.failedCheckSystemComponentConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemComponentConformity.targetClassName == "TestTarget"
        assert self.failedCheckSystemComponentConformity.targetClassId == 10
        assert self.failedCheckSystemComponentConformity.targetClassCode == 256
        assert self.failedCheckSystemComponentConformity.eventType == "failedCheckSystemComponentConformity"
        assert self.failedCheckSystemComponentConformity.event == "failed check system component conformity"
        assert self.failedCheckSystemComponentConformity.classType == "FailedCheckSystemComponentConformity"
        assert self.failedCheckSystemComponentConformity.className == "FailedCheckSystemComponentConformity"
        assert self.failedCheckSystemComponentConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemComponentConformity = FailedCheckSystemComponentConformity()
        assert defaultFailedCheckSystemComponentConformity.id == 0
        assert defaultFailedCheckSystemComponentConformity.readOnly == True
        assert defaultFailedCheckSystemComponentConformity.stateName == "isConform"
        assert defaultFailedCheckSystemComponentConformity.oldState == "False"
        assert defaultFailedCheckSystemComponentConformity.newState == "True"
        assert defaultFailedCheckSystemComponentConformity.targetComponentName == ""
        assert defaultFailedCheckSystemComponentConformity.targetComponentType == ""
        assert defaultFailedCheckSystemComponentConformity.targetSystemId == 0
        assert defaultFailedCheckSystemComponentConformity.targetId == 0
        assert defaultFailedCheckSystemComponentConformity.targetClassUuid == ""
        assert defaultFailedCheckSystemComponentConformity.targetClassName == ""
        assert defaultFailedCheckSystemComponentConformity.targetClassId == 0
        assert defaultFailedCheckSystemComponentConformity.targetClassCode == 0
        assert defaultFailedCheckSystemComponentConformity.eventType == "systemComponentStateError"
        assert defaultFailedCheckSystemComponentConformity.event == "failed check system component conformity"
        assert defaultFailedCheckSystemComponentConformity.eventCode == 500
        assert defaultFailedCheckSystemComponentConformity.eventLevel == 2
        assert defaultFailedCheckSystemComponentConformity.classType == "FailedCheckSystemComponentConformity"
        assert defaultFailedCheckSystemComponentConformity.className == "FailedCheckSystemComponentConformity"
        assert defaultFailedCheckSystemComponentConformity.isConform == True

        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemComponentConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemComponentConformity

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedCheckSystemComponentConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemComponentConformity.to_dict()
        createdFailedCheckSystemComponentConformity = FailedCheckSystemComponentConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemComponentConformity, FailedCheckSystemComponentConformity)
        assert createdFailedCheckSystemComponentConformity == self.failedCheckSystemComponentConformity
        assert createdFailedCheckSystemComponentConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemComponentConformity = FailedCheckSystemComponentConformity.__init_from_json__(self.failedCheckSystemComponentConformity.to_json())
        assert isinstance(createdFailedCheckSystemComponentConformity, FailedCheckSystemComponentConformity)
        assert createdFailedCheckSystemComponentConformity == self.failedCheckSystemComponentConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemComponentConformity = FailedCheckSystemComponentConformity.__init_from_bytes__(self.failedCheckSystemComponentConformity.to_bytes())
        assert isinstance(createdFailedCheckSystemComponentConformity, FailedCheckSystemComponentConformity)
        assert createdFailedCheckSystemComponentConformity == self.failedCheckSystemComponentConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedCheckSystemComponentConformity, attributeName, newValue)
            assert getattr(self.failedCheckSystemComponentConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemComponentConformity, attributeName, badValue)
            assert getattr(self.failedCheckSystemComponentConformity, attributeName) == newValue

            self.failedCheckSystemComponentConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemComponentConformity, attributeName, newValue)
            self.failedCheckSystemComponentConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemComponentConformity.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedCheckSystemComponentConformity, attributeName)
            setattr(self.failedCheckSystemComponentConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemComponentConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemComponentConformity.check_attributes_conformity() == False
            assert self.failedCheckSystemComponentConformity.isConform == False
            assert str(self.failedCheckSystemComponentConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemComponentConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemComponentConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemComponentConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentConformity.targetId == 55
        assert self.failedCheckSystemComponentConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentConformity.targetClassName == source.className
        assert self.failedCheckSystemComponentConformity.targetClassId == 12
        assert self.failedCheckSystemComponentConformity.targetClassCode == 0x120
        assert self.failedCheckSystemComponentConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentConformity.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemComponentConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentConformity.set_target_from_instance(source) == False

        self.failedCheckSystemComponentConformity.lock()
        assert self.failedCheckSystemComponentConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentConformity.set_target_from_component(source) == True
        assert self.failedCheckSystemComponentConformity.targetId == 55
        assert self.failedCheckSystemComponentConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentConformity.targetClassName == source.className
        assert self.failedCheckSystemComponentConformity.targetClassId == 12
        assert self.failedCheckSystemComponentConformity.targetClassCode == 0x120
        assert self.failedCheckSystemComponentConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentConformity.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentConformity.set_target_from_component(badSource) == False
        assert self.failedCheckSystemComponentConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentConformity.set_target_from_component(source) == False

        self.failedCheckSystemComponentConformity.lock()
        assert self.failedCheckSystemComponentConformity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemComponentConformity.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedCheckSystemComponentConformity.stateName == "isActive"
        assert self.failedCheckSystemComponentConformity.oldState == "old"
        assert self.failedCheckSystemComponentConformity.newState == "new"
        assert self.failedCheckSystemComponentConformity.targetComponentName == "new component"
        assert self.failedCheckSystemComponentConformity.targetComponentType == "soundCard"
        assert self.failedCheckSystemComponentConformity.targetSystemId == 8
        assert self.failedCheckSystemComponentConformity.targetId == 43
        assert self.failedCheckSystemComponentConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemComponentConformity.targetClassName == "NewTarget"
        assert self.failedCheckSystemComponentConformity.targetClassId == 11
        assert self.failedCheckSystemComponentConformity.targetClassCode == 257
        assert self.failedCheckSystemComponentConformity.description == "updated"

        assert self.failedCheckSystemComponentConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemComponentConformity.update("not_a_dict") == False
        assert self.failedCheckSystemComponentConformity.update({"readOnly": True}) == True
        assert self.failedCheckSystemComponentConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemComponentConformity.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCheckSystemComponentConformity.checksum
        assert "checksum" not in self.failedCheckSystemComponentConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemComponentConformity(readOnly=False)
        assert target.from_dict(self.failedCheckSystemComponentConformity.to_dict()) == True
        assert target == self.failedCheckSystemComponentConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemComponentConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemComponentConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemComponentConformity)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedCheckSystemComponentConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemComponentConformity.uuid == "restored-uuid"
        assert self.failedCheckSystemComponentConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemComponentConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemComponentConformity.checksum
        assert self.failedCheckSystemComponentConformity.restore_identity({}) == False
        assert self.failedCheckSystemComponentConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemComponentConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemComponentConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemComponentConformity.clone()
            assert clone.uuid != self.failedCheckSystemComponentConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemComponentConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemComponentConformity = self.build_failedCheckSystemComponentConformity(readOnly=True)
        assert lockedFailedCheckSystemComponentConformity.unlock() == True
        assert lockedFailedCheckSystemComponentConformity.instanceVersion == 2
        assert lockedFailedCheckSystemComponentConformity.unlock() == False
        assert lockedFailedCheckSystemComponentConformity.instanceVersion == 2
