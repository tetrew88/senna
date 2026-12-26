"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemStateError import *

class Test_operatingSystemStateError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemStateError

            attribute:
                operatingSystemStateError: class to test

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

    def build_operatingSystemStateError(self, readOnly: bool = False):
        return OperatingSystemStateError(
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
            eventType="operatingSystemStateError",
            event="operating system state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStateError",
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
            self.operatingSystemStateError = self.build_operatingSystemStateError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemStateError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemStateError, OperatingSystemError)
        assert isinstance(self.operatingSystemStateError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemStateError, SystemComponentStateError)
        assert isinstance(self.operatingSystemStateError, SystemComponentError)
        assert isinstance(self.operatingSystemStateError, SystemComponentEvent)
        assert isinstance(self.operatingSystemStateError, ClassStateError)
        assert isinstance(self.operatingSystemStateError, ClassStateEvent)
        assert isinstance(self.operatingSystemStateError, ClassError)
        assert isinstance(self.operatingSystemStateError, ClassEvent)
        assert isinstance(self.operatingSystemStateError, Error)
        assert isinstance(self.operatingSystemStateError, Event)
        assert isinstance(self.operatingSystemStateError, MainClass)
        assert isinstance(self.operatingSystemStateError, Exception)

        assert self.operatingSystemStateError.id == 1
        assert self.operatingSystemStateError.stateName == "readOnly"
        assert self.operatingSystemStateError.oldState == "False"
        assert self.operatingSystemStateError.newState == "True"
        assert self.operatingSystemStateError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemStateError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemStateError.targetComponentName == "test component"
        assert self.operatingSystemStateError.targetComponentType == "graphicCard"
        assert self.operatingSystemStateError.targetSystemId == 7
        assert self.operatingSystemStateError.targetId == 42
        assert self.operatingSystemStateError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemStateError.targetClassName == "TestTarget"
        assert self.operatingSystemStateError.targetClassId == 10
        assert self.operatingSystemStateError.targetClassCode == 256
        assert self.operatingSystemStateError.eventType == "operatingSystemStateError"
        assert self.operatingSystemStateError.event == "operating system state error"
        assert self.operatingSystemStateError.classType == "OperatingSystemStateError"
        assert self.operatingSystemStateError.className == "OperatingSystemStateError"
        assert self.operatingSystemStateError.isConform == True

    def test_creation(self):
        defaultOperatingSystemStateError = OperatingSystemStateError()
        assert defaultOperatingSystemStateError.id == 0
        assert defaultOperatingSystemStateError.readOnly == True
        assert defaultOperatingSystemStateError.stateName == ""
        assert defaultOperatingSystemStateError.oldState == ""
        assert defaultOperatingSystemStateError.newState == ""
        assert defaultOperatingSystemStateError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemStateError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemStateError.targetComponentName == ""
        assert defaultOperatingSystemStateError.targetComponentType == ""
        assert defaultOperatingSystemStateError.targetSystemId == 0
        assert defaultOperatingSystemStateError.targetId == 0
        assert defaultOperatingSystemStateError.targetClassUuid == ""
        assert defaultOperatingSystemStateError.targetClassName == ""
        assert defaultOperatingSystemStateError.targetClassId == 0
        assert defaultOperatingSystemStateError.targetClassCode == 0
        assert defaultOperatingSystemStateError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemStateError.event == "operating system state error"
        assert defaultOperatingSystemStateError.eventCode == 0
        assert defaultOperatingSystemStateError.eventLevel == 0
        assert defaultOperatingSystemStateError.classType == "OperatingSystemStateError"
        assert defaultOperatingSystemStateError.className == "OperatingSystemStateError"
        assert defaultOperatingSystemStateError.isConform == True

        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemStateError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemStateError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemStateError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemStateError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemStateError
        with self.assertRaises(Error):
            raise defaultOperatingSystemStateError
        with self.assertRaises(Event):
            raise defaultOperatingSystemStateError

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
                OperatingSystemStateError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemStateError.to_dict()
        createdOperatingSystemStateError = OperatingSystemStateError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemStateError, OperatingSystemStateError)
        assert createdOperatingSystemStateError == self.operatingSystemStateError
        assert createdOperatingSystemStateError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemStateError = OperatingSystemStateError.__init_from_json__(self.operatingSystemStateError.to_json())
        assert isinstance(createdOperatingSystemStateError, OperatingSystemStateError)
        assert createdOperatingSystemStateError == self.operatingSystemStateError

        with self.assertRaises(TypeError):
            OperatingSystemStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemStateError = OperatingSystemStateError.__init_from_bytes__(self.operatingSystemStateError.to_bytes())
        assert isinstance(createdOperatingSystemStateError, OperatingSystemStateError)
        assert createdOperatingSystemStateError == self.operatingSystemStateError

        with self.assertRaises(TypeError):
            OperatingSystemStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStateError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemStateError, attributeName, newValue)
            assert getattr(self.operatingSystemStateError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemStateError, attributeName, badValue)
            assert getattr(self.operatingSystemStateError, attributeName) == newValue

            self.operatingSystemStateError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemStateError, attributeName, newValue)
            self.operatingSystemStateError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemStateError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemStateError, attributeName)
            setattr(self.operatingSystemStateError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemStateError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemStateError.check_attributes_conformity() == False
            assert self.operatingSystemStateError.isConform == False
            assert str(self.operatingSystemStateError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemStateError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemStateError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemStateError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemStateError.set_target_from_instance(source) == True
        assert self.operatingSystemStateError.targetId == 55
        assert self.operatingSystemStateError.targetClassUuid == source.uuid
        assert self.operatingSystemStateError.targetClassName == source.className
        assert self.operatingSystemStateError.targetClassId == 12
        assert self.operatingSystemStateError.targetClassCode == 0x120
        assert self.operatingSystemStateError.targetComponentName == source.componentName
        assert self.operatingSystemStateError.targetComponentType == source.componentType
        assert self.operatingSystemStateError.targetSystemId == source.systemId
        assert self.operatingSystemStateError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateError.set_target_from_instance(badSource) == False
        assert self.operatingSystemStateError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateError.set_target_from_instance(source) == False

        self.operatingSystemStateError.lock()
        assert self.operatingSystemStateError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemStateError.set_target_from_component(source) == True
        assert self.operatingSystemStateError.targetId == 55
        assert self.operatingSystemStateError.targetClassUuid == source.uuid
        assert self.operatingSystemStateError.targetClassName == source.className
        assert self.operatingSystemStateError.targetClassId == 12
        assert self.operatingSystemStateError.targetClassCode == 0x120
        assert self.operatingSystemStateError.targetComponentName == source.componentName
        assert self.operatingSystemStateError.targetComponentType == source.componentType
        assert self.operatingSystemStateError.targetSystemId == source.systemId
        assert self.operatingSystemStateError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStateError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStateError.set_target_from_component(badSource) == False
        assert self.operatingSystemStateError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStateError.set_target_from_component(source) == False

        self.operatingSystemStateError.lock()
        assert self.operatingSystemStateError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemStateError.update({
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
        assert self.operatingSystemStateError.stateName == "isActive"
        assert self.operatingSystemStateError.oldState == "old"
        assert self.operatingSystemStateError.newState == "new"
        assert self.operatingSystemStateError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemStateError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemStateError.targetComponentName == "new component"
        assert self.operatingSystemStateError.targetComponentType == "soundCard"
        assert self.operatingSystemStateError.targetSystemId == 8
        assert self.operatingSystemStateError.targetId == 43
        assert self.operatingSystemStateError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemStateError.targetClassName == "NewTarget"
        assert self.operatingSystemStateError.targetClassId == 11
        assert self.operatingSystemStateError.targetClassCode == 257
        assert self.operatingSystemStateError.description == "updated"

        assert self.operatingSystemStateError.update({"unknownKey": 1}) == False
        assert self.operatingSystemStateError.update("not_a_dict") == False
        assert self.operatingSystemStateError.update({"readOnly": True}) == True
        assert self.operatingSystemStateError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemStateError.to_dict()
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
        assert data["checksum"] == self.operatingSystemStateError.checksum
        assert "checksum" not in self.operatingSystemStateError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemStateError(readOnly=False)
        assert target.from_dict(self.operatingSystemStateError.to_dict()) == True
        assert target == self.operatingSystemStateError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemStateError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemStateError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemStateError)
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
        assert self.operatingSystemStateError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemStateError.uuid == "restored-uuid"
        assert self.operatingSystemStateError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemStateError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemStateError.checksum
        assert self.operatingSystemStateError.restore_identity({}) == False
        assert self.operatingSystemStateError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemStateError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemStateError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemStateError.clone()
            assert clone.uuid != self.operatingSystemStateError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemStateError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemStateError = self.build_operatingSystemStateError(readOnly=True)
        assert lockedOperatingSystemStateError.unlock() == True
        assert lockedOperatingSystemStateError.instanceVersion == 2
        assert lockedOperatingSystemStateError.unlock() == False
        assert lockedOperatingSystemStateError.instanceVersion == 2
