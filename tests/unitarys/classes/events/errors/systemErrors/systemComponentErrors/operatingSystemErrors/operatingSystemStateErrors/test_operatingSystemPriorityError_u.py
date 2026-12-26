"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemPriorityError import *

class Test_operatingSystemPriorityError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemPriorityError

            attribute:
                operatingSystemPriorityError: class to test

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

    def build_operatingSystemPriorityError(self, readOnly: bool = False):
        return OperatingSystemPriorityError(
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
            eventType="operatingSystemPriorityError",
            event="operating system priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemPriorityError",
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
            self.operatingSystemPriorityError = self.build_operatingSystemPriorityError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemPriorityError, OperatingSystemPriorityError)
        assert isinstance(self.operatingSystemPriorityError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemPriorityError, OperatingSystemError)
        assert isinstance(self.operatingSystemPriorityError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemPriorityError, SystemComponentPriorityError)
        assert isinstance(self.operatingSystemPriorityError, SystemComponentStateError)
        assert isinstance(self.operatingSystemPriorityError, SystemComponentError)
        assert isinstance(self.operatingSystemPriorityError, SystemComponentEvent)
        assert isinstance(self.operatingSystemPriorityError, ClassStateError)
        assert isinstance(self.operatingSystemPriorityError, ClassStateEvent)
        assert isinstance(self.operatingSystemPriorityError, ClassError)
        assert isinstance(self.operatingSystemPriorityError, ClassEvent)
        assert isinstance(self.operatingSystemPriorityError, Error)
        assert isinstance(self.operatingSystemPriorityError, Event)
        assert isinstance(self.operatingSystemPriorityError, MainClass)
        assert isinstance(self.operatingSystemPriorityError, Exception)

        assert self.operatingSystemPriorityError.id == 1
        assert self.operatingSystemPriorityError.stateName == "readOnly"
        assert self.operatingSystemPriorityError.oldState == "False"
        assert self.operatingSystemPriorityError.newState == "True"
        assert self.operatingSystemPriorityError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemPriorityError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemPriorityError.targetComponentName == "test component"
        assert self.operatingSystemPriorityError.targetComponentType == "graphicCard"
        assert self.operatingSystemPriorityError.targetSystemId == 7
        assert self.operatingSystemPriorityError.targetId == 42
        assert self.operatingSystemPriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemPriorityError.targetClassName == "TestTarget"
        assert self.operatingSystemPriorityError.targetClassId == 10
        assert self.operatingSystemPriorityError.targetClassCode == 256
        assert self.operatingSystemPriorityError.eventType == "operatingSystemPriorityError"
        assert self.operatingSystemPriorityError.event == "operating system priority error"
        assert self.operatingSystemPriorityError.classType == "OperatingSystemPriorityError"
        assert self.operatingSystemPriorityError.className == "OperatingSystemPriorityError"
        assert self.operatingSystemPriorityError.isConform == True

    def test_creation(self):
        defaultOperatingSystemPriorityError = OperatingSystemPriorityError()
        assert defaultOperatingSystemPriorityError.id == 0
        assert defaultOperatingSystemPriorityError.readOnly == True
        assert defaultOperatingSystemPriorityError.stateName == "priority"
        assert defaultOperatingSystemPriorityError.oldState == "0"
        assert defaultOperatingSystemPriorityError.newState == "3"
        assert defaultOperatingSystemPriorityError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemPriorityError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemPriorityError.targetComponentName == ""
        assert defaultOperatingSystemPriorityError.targetComponentType == ""
        assert defaultOperatingSystemPriorityError.targetSystemId == 0
        assert defaultOperatingSystemPriorityError.targetId == 0
        assert defaultOperatingSystemPriorityError.targetClassUuid == ""
        assert defaultOperatingSystemPriorityError.targetClassName == ""
        assert defaultOperatingSystemPriorityError.targetClassId == 0
        assert defaultOperatingSystemPriorityError.targetClassCode == 0
        assert defaultOperatingSystemPriorityError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemPriorityError.event == "operating system priority error"
        assert defaultOperatingSystemPriorityError.eventCode == 403
        assert defaultOperatingSystemPriorityError.eventLevel == 2
        assert defaultOperatingSystemPriorityError.classType == "OperatingSystemPriorityError"
        assert defaultOperatingSystemPriorityError.className == "OperatingSystemPriorityError"
        assert defaultOperatingSystemPriorityError.isConform == True

        with self.assertRaises(OperatingSystemPriorityError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(Error):
            raise defaultOperatingSystemPriorityError
        with self.assertRaises(Event):
            raise defaultOperatingSystemPriorityError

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
                OperatingSystemPriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemPriorityError.to_dict()
        createdOperatingSystemPriorityError = OperatingSystemPriorityError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemPriorityError, OperatingSystemPriorityError)
        assert createdOperatingSystemPriorityError == self.operatingSystemPriorityError
        assert createdOperatingSystemPriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemPriorityError = OperatingSystemPriorityError.__init_from_json__(self.operatingSystemPriorityError.to_json())
        assert isinstance(createdOperatingSystemPriorityError, OperatingSystemPriorityError)
        assert createdOperatingSystemPriorityError == self.operatingSystemPriorityError

        with self.assertRaises(TypeError):
            OperatingSystemPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemPriorityError = OperatingSystemPriorityError.__init_from_bytes__(self.operatingSystemPriorityError.to_bytes())
        assert isinstance(createdOperatingSystemPriorityError, OperatingSystemPriorityError)
        assert createdOperatingSystemPriorityError == self.operatingSystemPriorityError

        with self.assertRaises(TypeError):
            OperatingSystemPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemPriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemPriorityError, attributeName, newValue)
            assert getattr(self.operatingSystemPriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemPriorityError, attributeName, badValue)
            assert getattr(self.operatingSystemPriorityError, attributeName) == newValue

            self.operatingSystemPriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemPriorityError, attributeName, newValue)
            self.operatingSystemPriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemPriorityError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemPriorityError, attributeName)
            setattr(self.operatingSystemPriorityError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemPriorityError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemPriorityError.check_attributes_conformity() == False
            assert self.operatingSystemPriorityError.isConform == False
            assert str(self.operatingSystemPriorityError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemPriorityError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemPriorityError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemPriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemPriorityError.set_target_from_instance(source) == True
        assert self.operatingSystemPriorityError.targetId == 55
        assert self.operatingSystemPriorityError.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityError.targetClassName == source.className
        assert self.operatingSystemPriorityError.targetClassId == 12
        assert self.operatingSystemPriorityError.targetClassCode == 0x120
        assert self.operatingSystemPriorityError.targetComponentName == source.componentName
        assert self.operatingSystemPriorityError.targetComponentType == source.componentType
        assert self.operatingSystemPriorityError.targetSystemId == source.systemId
        assert self.operatingSystemPriorityError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemPriorityError.set_target_from_instance(badSource) == False
        assert self.operatingSystemPriorityError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemPriorityError.set_target_from_instance(source) == False

        self.operatingSystemPriorityError.lock()
        assert self.operatingSystemPriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemPriorityError.set_target_from_component(source) == True
        assert self.operatingSystemPriorityError.targetId == 55
        assert self.operatingSystemPriorityError.targetClassUuid == source.uuid
        assert self.operatingSystemPriorityError.targetClassName == source.className
        assert self.operatingSystemPriorityError.targetClassId == 12
        assert self.operatingSystemPriorityError.targetClassCode == 0x120
        assert self.operatingSystemPriorityError.targetComponentName == source.componentName
        assert self.operatingSystemPriorityError.targetComponentType == source.componentType
        assert self.operatingSystemPriorityError.targetSystemId == source.systemId
        assert self.operatingSystemPriorityError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemPriorityError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemPriorityError.set_target_from_component(badSource) == False
        assert self.operatingSystemPriorityError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemPriorityError.set_target_from_component(source) == False

        self.operatingSystemPriorityError.lock()
        assert self.operatingSystemPriorityError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemPriorityError.update({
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
        assert self.operatingSystemPriorityError.stateName == "isActive"
        assert self.operatingSystemPriorityError.oldState == "old"
        assert self.operatingSystemPriorityError.newState == "new"
        assert self.operatingSystemPriorityError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemPriorityError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemPriorityError.targetComponentName == "new component"
        assert self.operatingSystemPriorityError.targetComponentType == "soundCard"
        assert self.operatingSystemPriorityError.targetSystemId == 8
        assert self.operatingSystemPriorityError.targetId == 43
        assert self.operatingSystemPriorityError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemPriorityError.targetClassName == "NewTarget"
        assert self.operatingSystemPriorityError.targetClassId == 11
        assert self.operatingSystemPriorityError.targetClassCode == 257
        assert self.operatingSystemPriorityError.description == "updated"

        assert self.operatingSystemPriorityError.update({"unknownKey": 1}) == False
        assert self.operatingSystemPriorityError.update("not_a_dict") == False
        assert self.operatingSystemPriorityError.update({"readOnly": True}) == True
        assert self.operatingSystemPriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemPriorityError.to_dict()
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
        assert data["checksum"] == self.operatingSystemPriorityError.checksum
        assert "checksum" not in self.operatingSystemPriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemPriorityError(readOnly=False)
        assert target.from_dict(self.operatingSystemPriorityError.to_dict()) == True
        assert target == self.operatingSystemPriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemPriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemPriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemPriorityError)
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
        assert self.operatingSystemPriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemPriorityError.uuid == "restored-uuid"
        assert self.operatingSystemPriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemPriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemPriorityError.checksum
        assert self.operatingSystemPriorityError.restore_identity({}) == False
        assert self.operatingSystemPriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemPriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemPriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemPriorityError.clone()
            assert clone.uuid != self.operatingSystemPriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemPriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemPriorityError = self.build_operatingSystemPriorityError(readOnly=True)
        assert lockedOperatingSystemPriorityError.unlock() == True
        assert lockedOperatingSystemPriorityError.instanceVersion == 2
        assert lockedOperatingSystemPriorityError.unlock() == False
        assert lockedOperatingSystemPriorityError.instanceVersion == 2
