"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemPriority import *

class Test_failedChangeOperatingSystemPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeOperatingSystemPriority

            attribute:
                failedChangeOperatingSystemPriority: class to test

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

    def build_failedChangeOperatingSystemPriority(self, readOnly: bool = False):
        return FailedChangeOperatingSystemPriority(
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
            eventType="failedChangeOperatingSystemPriority",
            event="failed change operating system priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeOperatingSystemPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeOperatingSystemPriority",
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
            self.failedChangeOperatingSystemPriority = self.build_failedChangeOperatingSystemPriority()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeOperatingSystemPriority, FailedChangeOperatingSystemPriority)
        assert isinstance(self.failedChangeOperatingSystemPriority, OperatingSystemStateError)
        assert isinstance(self.failedChangeOperatingSystemPriority, OperatingSystemError)
        assert isinstance(self.failedChangeOperatingSystemPriority, OperatingSystemEvent)
        assert isinstance(self.failedChangeOperatingSystemPriority, FailedChangeSystemComponentPriority)
        assert isinstance(self.failedChangeOperatingSystemPriority, SystemComponentStateError)
        assert isinstance(self.failedChangeOperatingSystemPriority, SystemComponentError)
        assert isinstance(self.failedChangeOperatingSystemPriority, SystemComponentEvent)
        assert isinstance(self.failedChangeOperatingSystemPriority, ClassStateError)
        assert isinstance(self.failedChangeOperatingSystemPriority, ClassStateEvent)
        assert isinstance(self.failedChangeOperatingSystemPriority, ClassError)
        assert isinstance(self.failedChangeOperatingSystemPriority, ClassEvent)
        assert isinstance(self.failedChangeOperatingSystemPriority, Error)
        assert isinstance(self.failedChangeOperatingSystemPriority, Event)
        assert isinstance(self.failedChangeOperatingSystemPriority, MainClass)
        assert isinstance(self.failedChangeOperatingSystemPriority, Exception)

        assert self.failedChangeOperatingSystemPriority.id == 1
        assert self.failedChangeOperatingSystemPriority.stateName == "readOnly"
        assert self.failedChangeOperatingSystemPriority.oldState == "False"
        assert self.failedChangeOperatingSystemPriority.newState == "True"
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemRelease == "11"
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedChangeOperatingSystemPriority.targetComponentName == "test component"
        assert self.failedChangeOperatingSystemPriority.targetComponentType == "graphicCard"
        assert self.failedChangeOperatingSystemPriority.targetSystemId == 7
        assert self.failedChangeOperatingSystemPriority.targetId == 42
        assert self.failedChangeOperatingSystemPriority.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeOperatingSystemPriority.targetClassName == "TestTarget"
        assert self.failedChangeOperatingSystemPriority.targetClassId == 10
        assert self.failedChangeOperatingSystemPriority.targetClassCode == 256
        assert self.failedChangeOperatingSystemPriority.eventType == "failedChangeOperatingSystemPriority"
        assert self.failedChangeOperatingSystemPriority.event == "failed change operating system priority"
        assert self.failedChangeOperatingSystemPriority.classType == "FailedChangeOperatingSystemPriority"
        assert self.failedChangeOperatingSystemPriority.className == "FailedChangeOperatingSystemPriority"
        assert self.failedChangeOperatingSystemPriority.isConform == True

    def test_creation(self):
        defaultFailedChangeOperatingSystemPriority = FailedChangeOperatingSystemPriority()
        assert defaultFailedChangeOperatingSystemPriority.id == 0
        assert defaultFailedChangeOperatingSystemPriority.readOnly == True
        assert defaultFailedChangeOperatingSystemPriority.stateName == "priority"
        assert defaultFailedChangeOperatingSystemPriority.oldState == "0"
        assert defaultFailedChangeOperatingSystemPriority.newState == "1"
        assert defaultFailedChangeOperatingSystemPriority.targetOperatingSystemRelease == ""
        assert defaultFailedChangeOperatingSystemPriority.targetOperatingSystemVersion == ""
        assert defaultFailedChangeOperatingSystemPriority.targetComponentName == ""
        assert defaultFailedChangeOperatingSystemPriority.targetComponentType == ""
        assert defaultFailedChangeOperatingSystemPriority.targetSystemId == 0
        assert defaultFailedChangeOperatingSystemPriority.targetId == 0
        assert defaultFailedChangeOperatingSystemPriority.targetClassUuid == ""
        assert defaultFailedChangeOperatingSystemPriority.targetClassName == ""
        assert defaultFailedChangeOperatingSystemPriority.targetClassId == 0
        assert defaultFailedChangeOperatingSystemPriority.targetClassCode == 0
        assert defaultFailedChangeOperatingSystemPriority.eventType == "operatingSystemStateError"
        assert defaultFailedChangeOperatingSystemPriority.event == "failed change operating system priority"
        assert defaultFailedChangeOperatingSystemPriority.eventCode == 500
        assert defaultFailedChangeOperatingSystemPriority.eventLevel == 2
        assert defaultFailedChangeOperatingSystemPriority.classType == "FailedChangeOperatingSystemPriority"
        assert defaultFailedChangeOperatingSystemPriority.className == "FailedChangeOperatingSystemPriority"
        assert defaultFailedChangeOperatingSystemPriority.isConform == True

        with self.assertRaises(FailedChangeOperatingSystemPriority):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(ClassError):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(Error):
            raise defaultFailedChangeOperatingSystemPriority
        with self.assertRaises(Event):
            raise defaultFailedChangeOperatingSystemPriority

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
                FailedChangeOperatingSystemPriority(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeOperatingSystemPriority.to_dict()
        createdFailedChangeOperatingSystemPriority = FailedChangeOperatingSystemPriority.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeOperatingSystemPriority, FailedChangeOperatingSystemPriority)
        assert createdFailedChangeOperatingSystemPriority == self.failedChangeOperatingSystemPriority
        assert createdFailedChangeOperatingSystemPriority.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemPriority.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeOperatingSystemPriority = FailedChangeOperatingSystemPriority.__init_from_json__(self.failedChangeOperatingSystemPriority.to_json())
        assert isinstance(createdFailedChangeOperatingSystemPriority, FailedChangeOperatingSystemPriority)
        assert createdFailedChangeOperatingSystemPriority == self.failedChangeOperatingSystemPriority

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemPriority.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeOperatingSystemPriority = FailedChangeOperatingSystemPriority.__init_from_bytes__(self.failedChangeOperatingSystemPriority.to_bytes())
        assert isinstance(createdFailedChangeOperatingSystemPriority, FailedChangeOperatingSystemPriority)
        assert createdFailedChangeOperatingSystemPriority == self.failedChangeOperatingSystemPriority

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemPriority.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeOperatingSystemPriority, attributeName, newValue)
            assert getattr(self.failedChangeOperatingSystemPriority, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeOperatingSystemPriority, attributeName, badValue)
            assert getattr(self.failedChangeOperatingSystemPriority, attributeName) == newValue

            self.failedChangeOperatingSystemPriority.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeOperatingSystemPriority, attributeName, newValue)
            self.failedChangeOperatingSystemPriority.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeOperatingSystemPriority.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeOperatingSystemPriority, attributeName)
            setattr(self.failedChangeOperatingSystemPriority, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeOperatingSystemPriority, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeOperatingSystemPriority.check_attributes_conformity() == False
            assert self.failedChangeOperatingSystemPriority.isConform == False
            assert str(self.failedChangeOperatingSystemPriority) == NOT_CONFORM_TEXT

            setattr(self.failedChangeOperatingSystemPriority, f"_{attributeName}", value)
            assert getattr(self.failedChangeOperatingSystemPriority, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeOperatingSystemPriority.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemPriority.set_target_from_instance(source) == True
        assert self.failedChangeOperatingSystemPriority.targetId == 55
        assert self.failedChangeOperatingSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemPriority.targetClassName == source.className
        assert self.failedChangeOperatingSystemPriority.targetClassId == 12
        assert self.failedChangeOperatingSystemPriority.targetClassCode == 0x120
        assert self.failedChangeOperatingSystemPriority.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemPriority.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemPriority.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedChangeOperatingSystemPriority.set_target_from_instance(badSource) == False
        assert self.failedChangeOperatingSystemPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeOperatingSystemPriority.set_target_from_instance(source) == False

        self.failedChangeOperatingSystemPriority.lock()
        assert self.failedChangeOperatingSystemPriority.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemPriority.set_target_from_component(source) == True
        assert self.failedChangeOperatingSystemPriority.targetId == 55
        assert self.failedChangeOperatingSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemPriority.targetClassName == source.className
        assert self.failedChangeOperatingSystemPriority.targetClassId == 12
        assert self.failedChangeOperatingSystemPriority.targetClassCode == 0x120
        assert self.failedChangeOperatingSystemPriority.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemPriority.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemPriority.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedChangeOperatingSystemPriority.set_target_from_component(badSource) == False
        assert self.failedChangeOperatingSystemPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeOperatingSystemPriority.set_target_from_component(source) == False

        self.failedChangeOperatingSystemPriority.lock()
        assert self.failedChangeOperatingSystemPriority.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeOperatingSystemPriority.update({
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
        assert self.failedChangeOperatingSystemPriority.stateName == "isActive"
        assert self.failedChangeOperatingSystemPriority.oldState == "old"
        assert self.failedChangeOperatingSystemPriority.newState == "new"
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemRelease == "12"
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemVersion == "12.0.1"
        assert self.failedChangeOperatingSystemPriority.targetComponentName == "new component"
        assert self.failedChangeOperatingSystemPriority.targetComponentType == "soundCard"
        assert self.failedChangeOperatingSystemPriority.targetSystemId == 8
        assert self.failedChangeOperatingSystemPriority.targetId == 43
        assert self.failedChangeOperatingSystemPriority.targetClassUuid == "new-target-uuid"
        assert self.failedChangeOperatingSystemPriority.targetClassName == "NewTarget"
        assert self.failedChangeOperatingSystemPriority.targetClassId == 11
        assert self.failedChangeOperatingSystemPriority.targetClassCode == 257
        assert self.failedChangeOperatingSystemPriority.description == "updated"

        assert self.failedChangeOperatingSystemPriority.update({"unknownKey": 1}) == False
        assert self.failedChangeOperatingSystemPriority.update("not_a_dict") == False
        assert self.failedChangeOperatingSystemPriority.update({"readOnly": True}) == True
        assert self.failedChangeOperatingSystemPriority.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeOperatingSystemPriority.to_dict()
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
        assert data["checksum"] == self.failedChangeOperatingSystemPriority.checksum
        assert "checksum" not in self.failedChangeOperatingSystemPriority.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeOperatingSystemPriority(readOnly=False)
        assert target.from_dict(self.failedChangeOperatingSystemPriority.to_dict()) == True
        assert target == self.failedChangeOperatingSystemPriority

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeOperatingSystemPriority.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeOperatingSystemPriority.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeOperatingSystemPriority)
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
        assert self.failedChangeOperatingSystemPriority.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeOperatingSystemPriority.uuid == "restored-uuid"
        assert self.failedChangeOperatingSystemPriority.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeOperatingSystemPriority.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeOperatingSystemPriority.checksum
        assert self.failedChangeOperatingSystemPriority.restore_identity({}) == False
        assert self.failedChangeOperatingSystemPriority.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeOperatingSystemPriority.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeOperatingSystemPriority.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeOperatingSystemPriority.clone()
            assert clone.uuid != self.failedChangeOperatingSystemPriority.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeOperatingSystemPriority.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeOperatingSystemPriority = self.build_failedChangeOperatingSystemPriority(readOnly=True)
        assert lockedFailedChangeOperatingSystemPriority.unlock() == True
        assert lockedFailedChangeOperatingSystemPriority.instanceVersion == 2
        assert lockedFailedChangeOperatingSystemPriority.unlock() == False
        assert lockedFailedChangeOperatingSystemPriority.instanceVersion == 2
