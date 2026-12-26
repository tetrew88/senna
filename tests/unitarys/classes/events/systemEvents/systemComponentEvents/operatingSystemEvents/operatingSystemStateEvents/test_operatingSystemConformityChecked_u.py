"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemConformityChecked import *

class Test_operatingSystemConformityChecked_u(unittest.TestCase):
    """
        testing class of the OperatingSystemConformityChecked

            attribute:
                operatingSystemConformityChecked: class to test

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

    def build_operatingSystemConformityChecked(self, readOnly: bool = False):
        return OperatingSystemConformityChecked(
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
            eventType="operatingSystemConformityChecked",
            event="operating system conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemConformityChecked",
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
            self.operatingSystemConformityChecked = self.build_operatingSystemConformityChecked()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemConformityChecked, OperatingSystemConformityChecked)
        assert isinstance(self.operatingSystemConformityChecked, OperatingSystemStateChanged)
        assert isinstance(self.operatingSystemConformityChecked, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemConformityChecked, OperatingSystemEvent)
        assert isinstance(self.operatingSystemConformityChecked, SystemComponentConformityChecked)
        assert isinstance(self.operatingSystemConformityChecked, SystemComponentStateChanged)
        assert isinstance(self.operatingSystemConformityChecked, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemConformityChecked, SystemComponentEvent)
        assert isinstance(self.operatingSystemConformityChecked, ClassStateEvent)
        assert isinstance(self.operatingSystemConformityChecked, ClassEvent)
        assert isinstance(self.operatingSystemConformityChecked, Event)
        assert isinstance(self.operatingSystemConformityChecked, MainClass)
        assert isinstance(self.operatingSystemConformityChecked, Exception)

        assert self.operatingSystemConformityChecked.id == 1
        assert self.operatingSystemConformityChecked.stateName == "readOnly"
        assert self.operatingSystemConformityChecked.oldState == "False"
        assert self.operatingSystemConformityChecked.newState == "True"
        assert self.operatingSystemConformityChecked.targetOperatingSystemRelease == "11"
        assert self.operatingSystemConformityChecked.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemConformityChecked.targetComponentName == "test component"
        assert self.operatingSystemConformityChecked.targetComponentType == "graphicCard"
        assert self.operatingSystemConformityChecked.targetSystemId == 7
        assert self.operatingSystemConformityChecked.targetId == 42
        assert self.operatingSystemConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemConformityChecked.targetClassName == "TestTarget"
        assert self.operatingSystemConformityChecked.targetClassId == 10
        assert self.operatingSystemConformityChecked.targetClassCode == 256
        assert self.operatingSystemConformityChecked.eventType == "operatingSystemConformityChecked"
        assert self.operatingSystemConformityChecked.event == "operating system conformity checked"
        assert self.operatingSystemConformityChecked.classType == "OperatingSystemConformityChecked"
        assert self.operatingSystemConformityChecked.className == "OperatingSystemConformityChecked"
        assert self.operatingSystemConformityChecked.isConform == True

    def test_creation(self):
        defaultOperatingSystemConformityChecked = OperatingSystemConformityChecked()
        assert defaultOperatingSystemConformityChecked.id == 0
        assert defaultOperatingSystemConformityChecked.readOnly == True
        assert defaultOperatingSystemConformityChecked.stateName == "isConform"
        assert defaultOperatingSystemConformityChecked.oldState == "False"
        assert defaultOperatingSystemConformityChecked.newState == "True"
        assert defaultOperatingSystemConformityChecked.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemConformityChecked.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemConformityChecked.targetComponentName == ""
        assert defaultOperatingSystemConformityChecked.targetComponentType == ""
        assert defaultOperatingSystemConformityChecked.targetSystemId == 0
        assert defaultOperatingSystemConformityChecked.targetId == 0
        assert defaultOperatingSystemConformityChecked.targetClassUuid == ""
        assert defaultOperatingSystemConformityChecked.targetClassName == ""
        assert defaultOperatingSystemConformityChecked.targetClassId == 0
        assert defaultOperatingSystemConformityChecked.targetClassCode == 0
        assert defaultOperatingSystemConformityChecked.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemConformityChecked.event == "operating system conformity checked"
        assert defaultOperatingSystemConformityChecked.eventCode == 0
        assert defaultOperatingSystemConformityChecked.eventLevel == 0
        assert defaultOperatingSystemConformityChecked.classType == "OperatingSystemConformityChecked"
        assert defaultOperatingSystemConformityChecked.className == "OperatingSystemConformityChecked"
        assert defaultOperatingSystemConformityChecked.isConform == True

        with self.assertRaises(OperatingSystemConformityChecked):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(OperatingSystemStateChanged):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemConformityChecked
        with self.assertRaises(Event):
            raise defaultOperatingSystemConformityChecked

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
                OperatingSystemConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemConformityChecked.to_dict()
        createdOperatingSystemConformityChecked = OperatingSystemConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemConformityChecked, OperatingSystemConformityChecked)
        assert createdOperatingSystemConformityChecked == self.operatingSystemConformityChecked
        assert createdOperatingSystemConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemConformityChecked = OperatingSystemConformityChecked.__init_from_json__(self.operatingSystemConformityChecked.to_json())
        assert isinstance(createdOperatingSystemConformityChecked, OperatingSystemConformityChecked)
        assert createdOperatingSystemConformityChecked == self.operatingSystemConformityChecked

        with self.assertRaises(TypeError):
            OperatingSystemConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemConformityChecked = OperatingSystemConformityChecked.__init_from_bytes__(self.operatingSystemConformityChecked.to_bytes())
        assert isinstance(createdOperatingSystemConformityChecked, OperatingSystemConformityChecked)
        assert createdOperatingSystemConformityChecked == self.operatingSystemConformityChecked

        with self.assertRaises(TypeError):
            OperatingSystemConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemConformityChecked, attributeName, newValue)
            assert getattr(self.operatingSystemConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemConformityChecked, attributeName, badValue)
            assert getattr(self.operatingSystemConformityChecked, attributeName) == newValue

            self.operatingSystemConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemConformityChecked, attributeName, newValue)
            self.operatingSystemConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemConformityChecked.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemConformityChecked, attributeName)
            setattr(self.operatingSystemConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemConformityChecked.check_attributes_conformity() == False
            assert self.operatingSystemConformityChecked.isConform == False
            assert str(self.operatingSystemConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemConformityChecked, f"_{attributeName}", value)
            assert getattr(self.operatingSystemConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemConformityChecked.set_target_from_instance(source) == True
        assert self.operatingSystemConformityChecked.targetId == 55
        assert self.operatingSystemConformityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemConformityChecked.targetClassName == source.className
        assert self.operatingSystemConformityChecked.targetClassId == 12
        assert self.operatingSystemConformityChecked.targetClassCode == 0x120
        assert self.operatingSystemConformityChecked.targetComponentName == source.componentName
        assert self.operatingSystemConformityChecked.targetComponentType == source.componentType
        assert self.operatingSystemConformityChecked.targetSystemId == source.systemId
        assert self.operatingSystemConformityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemConformityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemConformityChecked.set_target_from_instance(badSource) == False
        assert self.operatingSystemConformityChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemConformityChecked.set_target_from_instance(source) == False

        self.operatingSystemConformityChecked.lock()
        assert self.operatingSystemConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemConformityChecked.set_target_from_component(source) == True
        assert self.operatingSystemConformityChecked.targetId == 55
        assert self.operatingSystemConformityChecked.targetClassUuid == source.uuid
        assert self.operatingSystemConformityChecked.targetClassName == source.className
        assert self.operatingSystemConformityChecked.targetClassId == 12
        assert self.operatingSystemConformityChecked.targetClassCode == 0x120
        assert self.operatingSystemConformityChecked.targetComponentName == source.componentName
        assert self.operatingSystemConformityChecked.targetComponentType == source.componentType
        assert self.operatingSystemConformityChecked.targetSystemId == source.systemId
        assert self.operatingSystemConformityChecked.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemConformityChecked.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemConformityChecked.set_target_from_component(badSource) == False
        assert self.operatingSystemConformityChecked.targetId == 55

        source._componentName = 123
        assert self.operatingSystemConformityChecked.set_target_from_component(source) == False

        self.operatingSystemConformityChecked.lock()
        assert self.operatingSystemConformityChecked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemConformityChecked.update({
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
        assert self.operatingSystemConformityChecked.stateName == "isActive"
        assert self.operatingSystemConformityChecked.oldState == "old"
        assert self.operatingSystemConformityChecked.newState == "new"
        assert self.operatingSystemConformityChecked.targetOperatingSystemRelease == "12"
        assert self.operatingSystemConformityChecked.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemConformityChecked.targetComponentName == "new component"
        assert self.operatingSystemConformityChecked.targetComponentType == "soundCard"
        assert self.operatingSystemConformityChecked.targetSystemId == 8
        assert self.operatingSystemConformityChecked.targetId == 43
        assert self.operatingSystemConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemConformityChecked.targetClassName == "NewTarget"
        assert self.operatingSystemConformityChecked.targetClassId == 11
        assert self.operatingSystemConformityChecked.targetClassCode == 257
        assert self.operatingSystemConformityChecked.description == "updated"

        assert self.operatingSystemConformityChecked.update({"unknownKey": 1}) == False
        assert self.operatingSystemConformityChecked.update("not_a_dict") == False
        assert self.operatingSystemConformityChecked.update({"readOnly": True}) == True
        assert self.operatingSystemConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemConformityChecked.to_dict()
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
        assert data["checksum"] == self.operatingSystemConformityChecked.checksum
        assert "checksum" not in self.operatingSystemConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemConformityChecked(readOnly=False)
        assert target.from_dict(self.operatingSystemConformityChecked.to_dict()) == True
        assert target == self.operatingSystemConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemConformityChecked)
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
        assert self.operatingSystemConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemConformityChecked.uuid == "restored-uuid"
        assert self.operatingSystemConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemConformityChecked.checksum
        assert self.operatingSystemConformityChecked.restore_identity({}) == False
        assert self.operatingSystemConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemConformityChecked.clone()
            assert clone.uuid != self.operatingSystemConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemConformityChecked = self.build_operatingSystemConformityChecked(readOnly=True)
        assert lockedOperatingSystemConformityChecked.unlock() == True
        assert lockedOperatingSystemConformityChecked.instanceVersion == 2
        assert lockedOperatingSystemConformityChecked.unlock() == False
        assert lockedOperatingSystemConformityChecked.instanceVersion == 2
