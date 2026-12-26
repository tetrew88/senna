"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemDisabled import *

class Test_operatingSystemDisabled_u(unittest.TestCase):
    """
        testing class of the OperatingSystemDisabled

            attribute:
                operatingSystemDisabled: class to test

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

    def build_operatingSystemDisabled(self, readOnly: bool = False):
        return OperatingSystemDisabled(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemDisabled",
            event="operating system disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDisabled",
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
            self.operatingSystemDisabled = self.build_operatingSystemDisabled()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemDisabled, OperatingSystemDisabled)
        assert isinstance(self.operatingSystemDisabled, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemDisabled, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemDisabled, OperatingSystemEvent)
        assert isinstance(self.operatingSystemDisabled, SystemComponentDisabled)
        assert isinstance(self.operatingSystemDisabled, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemDisabled, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemDisabled, SystemComponentEvent)
        assert isinstance(self.operatingSystemDisabled, ClassStateEvent)
        assert isinstance(self.operatingSystemDisabled, ClassEvent)
        assert isinstance(self.operatingSystemDisabled, Event)
        assert isinstance(self.operatingSystemDisabled, MainClass)
        assert isinstance(self.operatingSystemDisabled, Exception)

        assert self.operatingSystemDisabled.id == 1
        assert self.operatingSystemDisabled.stateName == "readOnly"
        assert self.operatingSystemDisabled.oldState == "False"
        assert self.operatingSystemDisabled.newState == "True"
        assert self.operatingSystemDisabled.targetOperatingSystemRelease == "11"
        assert self.operatingSystemDisabled.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemDisabled.targetComponentName == "test component"
        assert self.operatingSystemDisabled.targetComponentType == "graphicCard"
        assert self.operatingSystemDisabled.targetSystemId == 7
        assert self.operatingSystemDisabled.targetId == 42
        assert self.operatingSystemDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemDisabled.targetClassName == "TestTarget"
        assert self.operatingSystemDisabled.targetClassId == 10
        assert self.operatingSystemDisabled.targetClassCode == 256
        assert self.operatingSystemDisabled.eventType == "operatingSystemDisabled"
        assert self.operatingSystemDisabled.event == "operating system disabled"
        assert self.operatingSystemDisabled.classType == "OperatingSystemDisabled"
        assert self.operatingSystemDisabled.className == "OperatingSystemDisabled"
        assert self.operatingSystemDisabled.isConform == True

    def test_creation(self):
        defaultOperatingSystemDisabled = OperatingSystemDisabled()
        assert defaultOperatingSystemDisabled.id == 0
        assert defaultOperatingSystemDisabled.readOnly == True
        assert defaultOperatingSystemDisabled.stateName == "isActive"
        assert defaultOperatingSystemDisabled.oldState == "True"
        assert defaultOperatingSystemDisabled.newState == "False"
        assert defaultOperatingSystemDisabled.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemDisabled.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemDisabled.targetComponentName == ""
        assert defaultOperatingSystemDisabled.targetComponentType == ""
        assert defaultOperatingSystemDisabled.targetSystemId == 0
        assert defaultOperatingSystemDisabled.targetId == 0
        assert defaultOperatingSystemDisabled.targetClassUuid == ""
        assert defaultOperatingSystemDisabled.targetClassName == ""
        assert defaultOperatingSystemDisabled.targetClassId == 0
        assert defaultOperatingSystemDisabled.targetClassCode == 0
        assert defaultOperatingSystemDisabled.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemDisabled.event == "operating system disabled"
        assert defaultOperatingSystemDisabled.eventCode == 0
        assert defaultOperatingSystemDisabled.eventLevel == 0
        assert defaultOperatingSystemDisabled.classType == "OperatingSystemDisabled"
        assert defaultOperatingSystemDisabled.className == "OperatingSystemDisabled"
        assert defaultOperatingSystemDisabled.isConform == True

        with self.assertRaises(OperatingSystemDisabled):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemDisabled
        with self.assertRaises(Event):
            raise defaultOperatingSystemDisabled

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                OperatingSystemDisabled(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemDisabled.to_dict()
        createdOperatingSystemDisabled = OperatingSystemDisabled.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemDisabled, OperatingSystemDisabled)
        assert createdOperatingSystemDisabled == self.operatingSystemDisabled
        assert createdOperatingSystemDisabled.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDisabled.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemDisabled = OperatingSystemDisabled.__init_from_json__(self.operatingSystemDisabled.to_json())
        assert isinstance(createdOperatingSystemDisabled, OperatingSystemDisabled)
        assert createdOperatingSystemDisabled == self.operatingSystemDisabled

        with self.assertRaises(TypeError):
            OperatingSystemDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDisabled.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemDisabled = OperatingSystemDisabled.__init_from_bytes__(self.operatingSystemDisabled.to_bytes())
        assert isinstance(createdOperatingSystemDisabled, OperatingSystemDisabled)
        assert createdOperatingSystemDisabled == self.operatingSystemDisabled

        with self.assertRaises(TypeError):
            OperatingSystemDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDisabled.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemDisabled, attributeName, newValue)
            assert getattr(self.operatingSystemDisabled, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemDisabled, attributeName, badValue)
            assert getattr(self.operatingSystemDisabled, attributeName) == newValue

            self.operatingSystemDisabled.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemDisabled, attributeName, newValue)
            self.operatingSystemDisabled.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemDisabled.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemDisabled, attributeName)
            setattr(self.operatingSystemDisabled, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemDisabled, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemDisabled.check_attributes_conformity() == False
            assert self.operatingSystemDisabled.isConform == False
            assert str(self.operatingSystemDisabled) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemDisabled, f"_{attributeName}", value)
            assert getattr(self.operatingSystemDisabled, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemDisabled.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemDisabled.set_target_from_instance(source) == True
        assert self.operatingSystemDisabled.targetId == 55
        assert self.operatingSystemDisabled.targetClassUuid == source.uuid
        assert self.operatingSystemDisabled.targetClassName == source.className
        assert self.operatingSystemDisabled.targetClassId == 12
        assert self.operatingSystemDisabled.targetClassCode == 0x120
        assert self.operatingSystemDisabled.targetComponentName == source.componentName
        assert self.operatingSystemDisabled.targetComponentType == source.componentType
        assert self.operatingSystemDisabled.targetSystemId == source.systemId
        assert self.operatingSystemDisabled.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDisabled.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDisabled.set_target_from_instance(badSource) == False
        assert self.operatingSystemDisabled.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDisabled.set_target_from_instance(source) == False

        self.operatingSystemDisabled.lock()
        assert self.operatingSystemDisabled.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemDisabled.set_target_from_component(source) == True
        assert self.operatingSystemDisabled.targetId == 55
        assert self.operatingSystemDisabled.targetClassUuid == source.uuid
        assert self.operatingSystemDisabled.targetClassName == source.className
        assert self.operatingSystemDisabled.targetClassId == 12
        assert self.operatingSystemDisabled.targetClassCode == 0x120
        assert self.operatingSystemDisabled.targetComponentName == source.componentName
        assert self.operatingSystemDisabled.targetComponentType == source.componentType
        assert self.operatingSystemDisabled.targetSystemId == source.systemId
        assert self.operatingSystemDisabled.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDisabled.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDisabled.set_target_from_component(badSource) == False
        assert self.operatingSystemDisabled.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDisabled.set_target_from_component(source) == False

        self.operatingSystemDisabled.lock()
        assert self.operatingSystemDisabled.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemDisabled.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.operatingSystemDisabled.stateName == "isActive"
        assert self.operatingSystemDisabled.oldState == "old"
        assert self.operatingSystemDisabled.newState == "new"
        assert self.operatingSystemDisabled.targetOperatingSystemRelease == "12"
        assert self.operatingSystemDisabled.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemDisabled.targetComponentName == "new component"
        assert self.operatingSystemDisabled.targetComponentType == "soundCard"
        assert self.operatingSystemDisabled.targetSystemId == 8
        assert self.operatingSystemDisabled.targetId == 43
        assert self.operatingSystemDisabled.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemDisabled.targetClassName == "NewTarget"
        assert self.operatingSystemDisabled.targetClassId == 11
        assert self.operatingSystemDisabled.targetClassCode == 257
        assert self.operatingSystemDisabled.description == "updated"

        assert self.operatingSystemDisabled.update({"unknownKey": 1}) == False
        assert self.operatingSystemDisabled.update("not_a_dict") == False
        assert self.operatingSystemDisabled.update({"readOnly": True}) == True
        assert self.operatingSystemDisabled.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemDisabled.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemDisabled.checksum
        assert "checksum" not in self.operatingSystemDisabled.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemDisabled(readOnly=False)
        assert target.from_dict(self.operatingSystemDisabled.to_dict()) == True
        assert target == self.operatingSystemDisabled

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemDisabled.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemDisabled.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemDisabled)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.operatingSystemDisabled.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemDisabled.uuid == "restored-uuid"
        assert self.operatingSystemDisabled.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemDisabled.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemDisabled.checksum
        assert self.operatingSystemDisabled.restore_identity({}) == False
        assert self.operatingSystemDisabled.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemDisabled.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemDisabled.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemDisabled.clone()
            assert clone.uuid != self.operatingSystemDisabled.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemDisabled.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemDisabled = self.build_operatingSystemDisabled(readOnly=True)
        assert lockedOperatingSystemDisabled.unlock() == True
        assert lockedOperatingSystemDisabled.instanceVersion == 2
        assert lockedOperatingSystemDisabled.unlock() == False
        assert lockedOperatingSystemDisabled.instanceVersion == 2
