"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentActivated import *

class Test_systemComponentActivated_u(unittest.TestCase):
    """
        testing class of the SystemComponentActivated

            attribute:
                systemComponentActivated: class to test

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

    def build_systemComponentActivated(self, readOnly: bool = False):
        return SystemComponentActivated(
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
            eventType="systemComponentActivated",
            event="system component activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentActivated",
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
            self.systemComponentActivated = self.build_systemComponentActivated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentActivated, SystemComponentActivated)
        assert isinstance(self.systemComponentActivated, SystemComponentStateChanged)
        assert isinstance(self.systemComponentActivated, SystemComponentStateEvent)
        assert isinstance(self.systemComponentActivated, SystemComponentEvent)
        assert isinstance(self.systemComponentActivated, ClassStateEvent)
        assert isinstance(self.systemComponentActivated, ClassEvent)
        assert isinstance(self.systemComponentActivated, Event)
        assert isinstance(self.systemComponentActivated, MainClass)
        assert isinstance(self.systemComponentActivated, Exception)

        assert self.systemComponentActivated.id == 1
        assert self.systemComponentActivated.stateName == "readOnly"
        assert self.systemComponentActivated.oldState == "False"
        assert self.systemComponentActivated.newState == "True"
        assert self.systemComponentActivated.targetComponentName == "test component"
        assert self.systemComponentActivated.targetComponentType == "graphicCard"
        assert self.systemComponentActivated.targetSystemId == 7
        assert self.systemComponentActivated.targetId == 42
        assert self.systemComponentActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentActivated.targetClassName == "TestTarget"
        assert self.systemComponentActivated.targetClassId == 10
        assert self.systemComponentActivated.targetClassCode == 256
        assert self.systemComponentActivated.eventType == "systemComponentActivated"
        assert self.systemComponentActivated.event == "system component activated"
        assert self.systemComponentActivated.classType == "SystemComponentActivated"
        assert self.systemComponentActivated.className == "SystemComponentActivated"
        assert self.systemComponentActivated.isConform == True

    def test_creation(self):
        defaultSystemComponentActivated = SystemComponentActivated()
        assert defaultSystemComponentActivated.id == 0
        assert defaultSystemComponentActivated.readOnly == True
        assert defaultSystemComponentActivated.stateName == "isActive"
        assert defaultSystemComponentActivated.oldState == "False"
        assert defaultSystemComponentActivated.newState == "True"
        assert defaultSystemComponentActivated.targetComponentName == ""
        assert defaultSystemComponentActivated.targetComponentType == ""
        assert defaultSystemComponentActivated.targetSystemId == 0
        assert defaultSystemComponentActivated.targetId == 0
        assert defaultSystemComponentActivated.targetClassUuid == ""
        assert defaultSystemComponentActivated.targetClassName == ""
        assert defaultSystemComponentActivated.targetClassId == 0
        assert defaultSystemComponentActivated.targetClassCode == 0
        assert defaultSystemComponentActivated.eventType == "systemComponentStateEvent"
        assert defaultSystemComponentActivated.event == "system component activated"
        assert defaultSystemComponentActivated.eventCode == 0
        assert defaultSystemComponentActivated.eventLevel == 0
        assert defaultSystemComponentActivated.classType == "SystemComponentActivated"
        assert defaultSystemComponentActivated.className == "SystemComponentActivated"
        assert defaultSystemComponentActivated.isConform == True

        with self.assertRaises(SystemComponentActivated):
            raise defaultSystemComponentActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemComponentActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemComponentActivated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemComponentActivated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentActivated
        with self.assertRaises(Event):
            raise defaultSystemComponentActivated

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
                SystemComponentActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentActivated.to_dict()
        createdSystemComponentActivated = SystemComponentActivated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentActivated, SystemComponentActivated)
        assert createdSystemComponentActivated == self.systemComponentActivated
        assert createdSystemComponentActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentActivated = SystemComponentActivated.__init_from_json__(self.systemComponentActivated.to_json())
        assert isinstance(createdSystemComponentActivated, SystemComponentActivated)
        assert createdSystemComponentActivated == self.systemComponentActivated

        with self.assertRaises(TypeError):
            SystemComponentActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentActivated = SystemComponentActivated.__init_from_bytes__(self.systemComponentActivated.to_bytes())
        assert isinstance(createdSystemComponentActivated, SystemComponentActivated)
        assert createdSystemComponentActivated == self.systemComponentActivated

        with self.assertRaises(TypeError):
            SystemComponentActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentActivated, attributeName, newValue)
            assert getattr(self.systemComponentActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentActivated, attributeName, badValue)
            assert getattr(self.systemComponentActivated, attributeName) == newValue

            self.systemComponentActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentActivated, attributeName, newValue)
            self.systemComponentActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentActivated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentActivated, attributeName)
            setattr(self.systemComponentActivated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentActivated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentActivated.check_attributes_conformity() == False
            assert self.systemComponentActivated.isConform == False
            assert str(self.systemComponentActivated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentActivated, f"_{attributeName}", value)
            assert getattr(self.systemComponentActivated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentActivated.set_target_from_instance(source) == True
        assert self.systemComponentActivated.targetId == 55
        assert self.systemComponentActivated.targetClassUuid == source.uuid
        assert self.systemComponentActivated.targetClassName == source.className
        assert self.systemComponentActivated.targetClassId == 12
        assert self.systemComponentActivated.targetClassCode == 0x120
        assert self.systemComponentActivated.targetComponentName == source.componentName
        assert self.systemComponentActivated.targetComponentType == source.componentType
        assert self.systemComponentActivated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentActivated.set_target_from_instance(badSource) == False
        assert self.systemComponentActivated.targetId == 55

        source._componentName = 123
        assert self.systemComponentActivated.set_target_from_instance(source) == False

        self.systemComponentActivated.lock()
        assert self.systemComponentActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentActivated.set_target_from_component(source) == True
        assert self.systemComponentActivated.targetId == 55
        assert self.systemComponentActivated.targetClassUuid == source.uuid
        assert self.systemComponentActivated.targetClassName == source.className
        assert self.systemComponentActivated.targetClassId == 12
        assert self.systemComponentActivated.targetClassCode == 0x120
        assert self.systemComponentActivated.targetComponentName == source.componentName
        assert self.systemComponentActivated.targetComponentType == source.componentType
        assert self.systemComponentActivated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentActivated.set_target_from_component(badSource) == False
        assert self.systemComponentActivated.targetId == 55

        source._componentName = 123
        assert self.systemComponentActivated.set_target_from_component(source) == False

        self.systemComponentActivated.lock()
        assert self.systemComponentActivated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentActivated.update({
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
        assert self.systemComponentActivated.stateName == "isActive"
        assert self.systemComponentActivated.oldState == "old"
        assert self.systemComponentActivated.newState == "new"
        assert self.systemComponentActivated.targetComponentName == "new component"
        assert self.systemComponentActivated.targetComponentType == "soundCard"
        assert self.systemComponentActivated.targetSystemId == 8
        assert self.systemComponentActivated.targetId == 43
        assert self.systemComponentActivated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentActivated.targetClassName == "NewTarget"
        assert self.systemComponentActivated.targetClassId == 11
        assert self.systemComponentActivated.targetClassCode == 257
        assert self.systemComponentActivated.description == "updated"

        assert self.systemComponentActivated.update({"unknownKey": 1}) == False
        assert self.systemComponentActivated.update("not_a_dict") == False
        assert self.systemComponentActivated.update({"readOnly": True}) == True
        assert self.systemComponentActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentActivated.to_dict()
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
        assert data["checksum"] == self.systemComponentActivated.checksum
        assert "checksum" not in self.systemComponentActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentActivated(readOnly=False)
        assert target.from_dict(self.systemComponentActivated.to_dict()) == True
        assert target == self.systemComponentActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentActivated)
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
        assert self.systemComponentActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentActivated.uuid == "restored-uuid"
        assert self.systemComponentActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentActivated.checksum
        assert self.systemComponentActivated.restore_identity({}) == False
        assert self.systemComponentActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentActivated.clone()
            assert clone.uuid != self.systemComponentActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentActivated = self.build_systemComponentActivated(readOnly=True)
        assert lockedSystemComponentActivated.unlock() == True
        assert lockedSystemComponentActivated.instanceVersion == 2
        assert lockedSystemComponentActivated.unlock() == False
        assert lockedSystemComponentActivated.instanceVersion == 2
