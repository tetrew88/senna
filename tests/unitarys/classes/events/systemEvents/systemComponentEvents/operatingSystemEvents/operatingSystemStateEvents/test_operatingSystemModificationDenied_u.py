"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemModificationDenied import *

class Test_operatingSystemModificationDenied_u(unittest.TestCase):
    """
        testing class of the OperatingSystemModificationDenied

            attribute:
                operatingSystemModificationDenied: class to test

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

    def build_operatingSystemModificationDenied(self, readOnly: bool = False):
        return OperatingSystemModificationDenied(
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
            eventType="operatingSystemModificationDenied",
            event="operating system modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemModificationDenied",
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
            self.operatingSystemModificationDenied = self.build_operatingSystemModificationDenied()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemModificationDenied, OperatingSystemModificationDenied)
        assert isinstance(self.operatingSystemModificationDenied, OperatingSystemStateEvent)
        assert isinstance(self.operatingSystemModificationDenied, OperatingSystemEvent)
        assert isinstance(self.operatingSystemModificationDenied, SystemComponentModificationDenied)
        assert isinstance(self.operatingSystemModificationDenied, SystemComponentStateEvent)
        assert isinstance(self.operatingSystemModificationDenied, SystemComponentEvent)
        assert isinstance(self.operatingSystemModificationDenied, ClassStateEvent)
        assert isinstance(self.operatingSystemModificationDenied, ClassEvent)
        assert isinstance(self.operatingSystemModificationDenied, Event)
        assert isinstance(self.operatingSystemModificationDenied, MainClass)
        assert isinstance(self.operatingSystemModificationDenied, Exception)

        assert self.operatingSystemModificationDenied.id == 1
        assert self.operatingSystemModificationDenied.stateName == "readOnly"
        assert self.operatingSystemModificationDenied.oldState == "False"
        assert self.operatingSystemModificationDenied.newState == "True"
        assert self.operatingSystemModificationDenied.targetOperatingSystemRelease == "11"
        assert self.operatingSystemModificationDenied.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemModificationDenied.targetComponentName == "test component"
        assert self.operatingSystemModificationDenied.targetComponentType == "graphicCard"
        assert self.operatingSystemModificationDenied.targetSystemId == 7
        assert self.operatingSystemModificationDenied.targetId == 42
        assert self.operatingSystemModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemModificationDenied.targetClassName == "TestTarget"
        assert self.operatingSystemModificationDenied.targetClassId == 10
        assert self.operatingSystemModificationDenied.targetClassCode == 256
        assert self.operatingSystemModificationDenied.eventType == "operatingSystemModificationDenied"
        assert self.operatingSystemModificationDenied.event == "operating system modification denied"
        assert self.operatingSystemModificationDenied.classType == "OperatingSystemModificationDenied"
        assert self.operatingSystemModificationDenied.className == "OperatingSystemModificationDenied"
        assert self.operatingSystemModificationDenied.isConform == True

    def test_creation(self):
        defaultOperatingSystemModificationDenied = OperatingSystemModificationDenied()
        assert defaultOperatingSystemModificationDenied.id == 0
        assert defaultOperatingSystemModificationDenied.readOnly == True
        assert defaultOperatingSystemModificationDenied.stateName == "readOnly"
        assert defaultOperatingSystemModificationDenied.oldState == "True"
        assert defaultOperatingSystemModificationDenied.newState == "True"
        assert defaultOperatingSystemModificationDenied.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemModificationDenied.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemModificationDenied.targetComponentName == ""
        assert defaultOperatingSystemModificationDenied.targetComponentType == ""
        assert defaultOperatingSystemModificationDenied.targetSystemId == 0
        assert defaultOperatingSystemModificationDenied.targetId == 0
        assert defaultOperatingSystemModificationDenied.targetClassUuid == ""
        assert defaultOperatingSystemModificationDenied.targetClassName == ""
        assert defaultOperatingSystemModificationDenied.targetClassId == 0
        assert defaultOperatingSystemModificationDenied.targetClassCode == 0
        assert defaultOperatingSystemModificationDenied.eventType == "operatingSystemStateEvent"
        assert defaultOperatingSystemModificationDenied.event == "operating system modification denied"
        assert defaultOperatingSystemModificationDenied.eventCode == 0
        assert defaultOperatingSystemModificationDenied.eventLevel == 2
        assert defaultOperatingSystemModificationDenied.classType == "OperatingSystemModificationDenied"
        assert defaultOperatingSystemModificationDenied.className == "OperatingSystemModificationDenied"
        assert defaultOperatingSystemModificationDenied.isConform == True

        with self.assertRaises(OperatingSystemModificationDenied):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(OperatingSystemStateEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemModificationDenied
        with self.assertRaises(Event):
            raise defaultOperatingSystemModificationDenied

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
                OperatingSystemModificationDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemModificationDenied.to_dict()
        createdOperatingSystemModificationDenied = OperatingSystemModificationDenied.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemModificationDenied, OperatingSystemModificationDenied)
        assert createdOperatingSystemModificationDenied == self.operatingSystemModificationDenied
        assert createdOperatingSystemModificationDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemModificationDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemModificationDenied = OperatingSystemModificationDenied.__init_from_json__(self.operatingSystemModificationDenied.to_json())
        assert isinstance(createdOperatingSystemModificationDenied, OperatingSystemModificationDenied)
        assert createdOperatingSystemModificationDenied == self.operatingSystemModificationDenied

        with self.assertRaises(TypeError):
            OperatingSystemModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemModificationDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemModificationDenied = OperatingSystemModificationDenied.__init_from_bytes__(self.operatingSystemModificationDenied.to_bytes())
        assert isinstance(createdOperatingSystemModificationDenied, OperatingSystemModificationDenied)
        assert createdOperatingSystemModificationDenied == self.operatingSystemModificationDenied

        with self.assertRaises(TypeError):
            OperatingSystemModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemModificationDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemModificationDenied, attributeName, newValue)
            assert getattr(self.operatingSystemModificationDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemModificationDenied, attributeName, badValue)
            assert getattr(self.operatingSystemModificationDenied, attributeName) == newValue

            self.operatingSystemModificationDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemModificationDenied, attributeName, newValue)
            self.operatingSystemModificationDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemModificationDenied.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemModificationDenied, attributeName)
            setattr(self.operatingSystemModificationDenied, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemModificationDenied, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemModificationDenied.check_attributes_conformity() == False
            assert self.operatingSystemModificationDenied.isConform == False
            assert str(self.operatingSystemModificationDenied) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemModificationDenied, f"_{attributeName}", value)
            assert getattr(self.operatingSystemModificationDenied, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemModificationDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemModificationDenied.set_target_from_instance(source) == True
        assert self.operatingSystemModificationDenied.targetId == 55
        assert self.operatingSystemModificationDenied.targetClassUuid == source.uuid
        assert self.operatingSystemModificationDenied.targetClassName == source.className
        assert self.operatingSystemModificationDenied.targetClassId == 12
        assert self.operatingSystemModificationDenied.targetClassCode == 0x120
        assert self.operatingSystemModificationDenied.targetComponentName == source.componentName
        assert self.operatingSystemModificationDenied.targetComponentType == source.componentType
        assert self.operatingSystemModificationDenied.targetSystemId == source.systemId
        assert self.operatingSystemModificationDenied.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemModificationDenied.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemModificationDenied.set_target_from_instance(badSource) == False
        assert self.operatingSystemModificationDenied.targetId == 55

        source._componentName = 123
        assert self.operatingSystemModificationDenied.set_target_from_instance(source) == False

        self.operatingSystemModificationDenied.lock()
        assert self.operatingSystemModificationDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemModificationDenied.set_target_from_component(source) == True
        assert self.operatingSystemModificationDenied.targetId == 55
        assert self.operatingSystemModificationDenied.targetClassUuid == source.uuid
        assert self.operatingSystemModificationDenied.targetClassName == source.className
        assert self.operatingSystemModificationDenied.targetClassId == 12
        assert self.operatingSystemModificationDenied.targetClassCode == 0x120
        assert self.operatingSystemModificationDenied.targetComponentName == source.componentName
        assert self.operatingSystemModificationDenied.targetComponentType == source.componentType
        assert self.operatingSystemModificationDenied.targetSystemId == source.systemId
        assert self.operatingSystemModificationDenied.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemModificationDenied.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemModificationDenied.set_target_from_component(badSource) == False
        assert self.operatingSystemModificationDenied.targetId == 55

        source._componentName = 123
        assert self.operatingSystemModificationDenied.set_target_from_component(source) == False

        self.operatingSystemModificationDenied.lock()
        assert self.operatingSystemModificationDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemModificationDenied.update({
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
        assert self.operatingSystemModificationDenied.stateName == "isActive"
        assert self.operatingSystemModificationDenied.oldState == "old"
        assert self.operatingSystemModificationDenied.newState == "new"
        assert self.operatingSystemModificationDenied.targetOperatingSystemRelease == "12"
        assert self.operatingSystemModificationDenied.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemModificationDenied.targetComponentName == "new component"
        assert self.operatingSystemModificationDenied.targetComponentType == "soundCard"
        assert self.operatingSystemModificationDenied.targetSystemId == 8
        assert self.operatingSystemModificationDenied.targetId == 43
        assert self.operatingSystemModificationDenied.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemModificationDenied.targetClassName == "NewTarget"
        assert self.operatingSystemModificationDenied.targetClassId == 11
        assert self.operatingSystemModificationDenied.targetClassCode == 257
        assert self.operatingSystemModificationDenied.description == "updated"

        assert self.operatingSystemModificationDenied.update({"unknownKey": 1}) == False
        assert self.operatingSystemModificationDenied.update("not_a_dict") == False
        assert self.operatingSystemModificationDenied.update({"readOnly": True}) == True
        assert self.operatingSystemModificationDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemModificationDenied.to_dict()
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
        assert data["checksum"] == self.operatingSystemModificationDenied.checksum
        assert "checksum" not in self.operatingSystemModificationDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemModificationDenied(readOnly=False)
        assert target.from_dict(self.operatingSystemModificationDenied.to_dict()) == True
        assert target == self.operatingSystemModificationDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemModificationDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemModificationDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemModificationDenied)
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
        assert self.operatingSystemModificationDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemModificationDenied.uuid == "restored-uuid"
        assert self.operatingSystemModificationDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemModificationDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemModificationDenied.checksum
        assert self.operatingSystemModificationDenied.restore_identity({}) == False
        assert self.operatingSystemModificationDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemModificationDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemModificationDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemModificationDenied.clone()
            assert clone.uuid != self.operatingSystemModificationDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemModificationDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemModificationDenied = self.build_operatingSystemModificationDenied(readOnly=True)
        assert lockedOperatingSystemModificationDenied.unlock() == True
        assert lockedOperatingSystemModificationDenied.instanceVersion == 2
        assert lockedOperatingSystemModificationDenied.unlock() == False
        assert lockedOperatingSystemModificationDenied.instanceVersion == 2
