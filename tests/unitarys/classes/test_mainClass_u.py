"""extra import"""
import json
import os
import time
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.mainClass import *


class RefusedDatetime(datetime):
    """
        datetime refused by the system, like Windows does for the local dates before 1970
    """
    def astimezone(self, tz=None):
        if self.tzinfo is None or tz is None:
            raise OSError("date refused by the system")

        return datetime.astimezone(self, tz)


class Test_mainClass(unittest.TestCase):
    """
        testing class of the MainClass

            attribute:
                mainClass: class to test

            test list:
                class conformity
                creation

                properties:
                    id
                    readOnly
                    instantiationDatetime
                    classId
                    classType
                    classCode
                    classLevel
                    className
                    classDescription
                    instanceVersion
                    lastModificationDatetime
                    description
                    extraData
                    tags
                    sourceName
                    timeToLive
                    priority
                    checksum
                    isActive
                    isConform
                    isExpired
                    uuid
                    strInstantiationDatetime
                    strLastModificationDatetime
                    instantiationDatetimeIsoFormat
                    lastModificationDatetimeIsoFormat

                methods:
                    static methods:
                        check_attribute_type_conformity
                        get_utc_datetime
                        get_utc_datetime_from_iso_format
                        get_local_datetime
                        get_displayed_datetime
                        get_str_datetime
                        remove_local_datetimes
                        get_attributes_names
                        get_restored_attributes_names
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        class with its own attributes built again (mod)

                    check methods:
                        check_id_conformity
                        check_readOnly_conformity
                        check_instantiationDatetime_conformity
                        check_classId_conformity
                        check_classType_conformity
                        check_classCode_conformity
                        check_classLevel_conformity
                        check_className_conformity
                        check_classDescription_conformity
                        check_instanceVersion_conformity
                        check_lastModificationDatetime_conformity
                        check_description_conformity
                        check_extraData_conformity
                        check_tags_conformity
                        check_sourceName_conformity
                        check_timeToLive_conformity
                        check_priority_conformity
                        check_checksum_conformity
                        check_isActive_conformity
                        check_isConform_conformity
                        check_isExpired_conformity
                        check_uuid_conformity
                        check_strInstantiationDatetime_conformity
                        check_strLastModificationDatetime_conformity
                        check_instantiationDatetimeIsoFormat_conformity
                        check_lastModificationDatetimeIsoFormat_conformity
                        check_attributes_conformity
                        check_conformity

                    have methods:
                        have_tag

                    add methods:
                        add_tag

                    remove methods:
                        remove_tag

                    reset methods:
                        reset_timeToLive

                    lock methods:
                        lock
                        unlock

                    update methods:
                        update
                        update_lastModificationDatetime
                        update_instanceVersion
                        update_update_informations

                    gestion methods:
                        activate
                        disable

                    trans type methods:
                        to_dict
                        from_dict
                        to_json
                        from_json
                        to_bytes
                        from_bytes

                    base methods:
                        __str__
                        __repr__
                        __eq__
                        __ne__
                        diff
                        clone
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.mainClass = MainClass(
            id=1,
            readOnly=False,
            classType="testType",
            description="testDescription",
            extraData={"key": "value"},
            classId=10,
            classLevel=1,
            classCode=0x10,
            className="testName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["tag1"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.mainClass, MainClass)
        assert self.mainClass.id == 1
        assert self.mainClass.readOnly == False
        assert self.mainClass.classType == "testType"
        assert self.mainClass.description == "testDescription"
        assert self.mainClass.extraData == {"key": "value"}
        assert self.mainClass.classId == 10
        assert self.mainClass.classLevel == 1
        assert self.mainClass.classCode == 0x10
        assert self.mainClass.className == "testName"
        assert self.mainClass.isActive == True
        assert self.mainClass.instanceVersion == 1
        assert self.mainClass.classDescription == "testClassDescription"
        assert self.mainClass.tags == ["tag1"]
        assert self.mainClass.sourceName == "testSource"
        assert self.mainClass.timeToLive == 60
        assert self.mainClass.priority == 2
        assert self.mainClass.isConform == True


    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultObj1 = MainClass(readOnly=False)
        defaultObj2 = MainClass(readOnly=False)

        assert defaultObj1.id == 0
        assert defaultObj1.tags == []
        assert defaultObj1.extraData == {}
        assert defaultObj1.isConform == True

        defaultObj1.add_tag("isolated_tag")
        defaultObj1.extraData["isolated"] = True
        assert "isolated_tag" not in defaultObj2.tags
        assert "isolated" not in defaultObj2.extraData

        with self.assertRaises(TypeError):
            MainClass(id="bad_id")
        with self.assertRaises(TypeError):
            MainClass(readOnly="bad_bool")
        with self.assertRaises(TypeError):
            MainClass(classType=123)
        with self.assertRaises(TypeError):
            MainClass(description=123)
        with self.assertRaises(TypeError):
            MainClass(extraData="bad_dict")
        with self.assertRaises(TypeError):
            MainClass(classId="bad_int")
        with self.assertRaises(TypeError):
            MainClass(classLevel="bad_int")
        with self.assertRaises(TypeError):
            MainClass(classCode="bad_int")
        with self.assertRaises(TypeError):
            MainClass(className=123)
        with self.assertRaises(TypeError):
            MainClass(isActive="bad_bool")
        with self.assertRaises(TypeError):
            MainClass(instanceVersion="bad_int")
        with self.assertRaises(TypeError):
            MainClass(classDescription=123)
        with self.assertRaises(TypeError):
            MainClass(tags="bad_list")
        with self.assertRaises(TypeError):
            MainClass(sourceName=123)
        with self.assertRaises(TypeError):
            MainClass(timeToLive="bad_int")
        with self.assertRaises(TypeError):
            MainClass(priority="bad_int")


    ###static methods###
    def use_timezone(self, timezoneName):
        """
            put the test at the hour of another timezone, the original timezone is given back at the end of the test
        """
        if not hasattr(time, "tzset"):
            self.skipTest("this system does not allow to change the timezone of a program")

        environment = mock.patch.dict(os.environ, {"TZ": timezoneName})
        self.addCleanup(time.tzset)
        self.addCleanup(environment.stop)
        environment.start()
        time.tzset()

    def test_get_utc_datetime(self):
        utcDatetime = datetime(2026, 12, 26, 13, 30, tzinfo=timezone.utc)
        assert MainClass.get_utc_datetime(utcDatetime) == utcDatetime
        assert MainClass.get_utc_datetime(datetime(2026, 12, 26, 22, 30, tzinfo=timezone(timedelta(hours=9)))) == utcDatetime
        assert MainClass.get_utc_datetime(datetime(2026, 12, 26, 14, 30)).tzinfo is timezone.utc
        assert MainClass.get_utc_datetime("bad_value") is None
        assert MainClass.get_utc_datetime(None) is None

        # before the first year in UTC
        assert MainClass.get_utc_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2)))) is None

        with mock.patch.object(time, "timezone", -3600):
            assert MainClass.get_utc_datetime(RefusedDatetime(1950, 7, 14, 12, 0)) == datetime(1950, 7, 14, 11, 0, tzinfo=timezone.utc)
            assert MainClass.get_utc_datetime(RefusedDatetime(1, 1, 1)) is None

    def test_get_utc_datetime_from_iso_format(self):
        utcDatetime = datetime(2026, 12, 26, 13, 30, tzinfo=timezone.utc)
        assert MainClass.get_utc_datetime_from_iso_format("2026-12-26T13:30:00+00:00") == utcDatetime
        assert MainClass.get_utc_datetime_from_iso_format("2026-12-26T14:30:00+01:00") == utcDatetime

        for badValue in ["bad_value", "", "0001-01-01T00:00:00+02:00"]:
            with self.assertRaises(ValueError):
                MainClass.get_utc_datetime_from_iso_format(badValue)

        with self.assertRaises(TypeError):
            MainClass.get_utc_datetime_from_iso_format(None)

    def test_get_local_datetime(self):
        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert MainClass.get_local_datetime(localDatetime) == localDatetime
        assert MainClass.get_local_datetime(MainClass.get_utc_datetime(localDatetime)) == localDatetime
        assert MainClass.get_local_datetime("bad_value") is None
        assert MainClass.get_local_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2)))) is None

        with mock.patch.object(time, "timezone", -3600):
            assert MainClass.get_local_datetime(RefusedDatetime(1950, 7, 14, 11, 0, tzinfo=timezone.utc)) == datetime(1950, 7, 14, 12, 0)

        with mock.patch.object(time, "timezone", 3600):
            assert MainClass.get_local_datetime(RefusedDatetime(1, 1, 1, tzinfo=timezone.utc)) is None

    def test_get_displayed_datetime(self):
        localDatetime = datetime(2026, 12, 26, 14, 30)
        tokyoDatetime = datetime(2026, 12, 26, 14, 30, tzinfo=timezone(timedelta(hours=9)))
        firstDatetime = RefusedDatetime(1, 1, 1, tzinfo=timezone.utc)

        assert MainClass.get_displayed_datetime(localDatetime) is localDatetime
        assert MainClass.get_displayed_datetime(MainClass.get_utc_datetime(localDatetime)) == localDatetime
        assert MainClass.get_displayed_datetime(tokyoDatetime) is tokyoDatetime

        # this hour does not exist in local time: it stays in UTC
        with mock.patch.object(time, "timezone", 3600):
            assert MainClass.get_displayed_datetime(firstDatetime) is firstDatetime

    def test_remove_local_datetimes(self):
        data = self.mainClass.to_dict()
        cleanedData = MainClass.remove_local_datetimes(data)

        assert set(data.keys()) - set(cleanedData.keys()) == {"strInstantiationDatetime", "strLastModificationDatetime"}
        assert cleanedData["instantiationDatetimeIsoFormat"] == data["instantiationDatetimeIsoFormat"]
        assert "strInstantiationDatetime" in data

        # the classes contained in the data are cleaned too
        assert MainClass.remove_local_datetimes({"components": [data]}) == {"components": [cleanedData]}

        # a value of the user is never removed
        assert MainClass.remove_local_datetimes({"strEventDatetime": "user text"}) == {"strEventDatetime": "user text"}

    def test_datetimes_are_in_utc(self):
        with freeze_time("2026-12-26 13:30:00"):
            mainClass = MainClass(readOnly=False)

        assert mainClass.instantiationDatetime == datetime(2026, 12, 26, 13, 30, tzinfo=timezone.utc)
        assert mainClass.instantiationDatetimeIsoFormat == "2026-12-26T13:30:00+00:00"
        assert mainClass.lastModificationDatetimeIsoFormat == "2026-12-26T13:30:00+00:00"

        mainClass.lastModificationDatetime = datetime(2026, 12, 26, 23, 30, tzinfo=timezone(timedelta(hours=9)))
        assert mainClass.lastModificationDatetimeIsoFormat == "2026-12-26T14:30:00+00:00"

        with self.assertRaises(ValueError):
            mainClass.lastModificationDatetime = datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2)))

        assert mainClass.lastModificationDatetimeIsoFormat == "2026-12-26T14:30:00+00:00"

    def test_datetimes_are_shown_in_local_time(self):
        with freeze_time("2026-12-26 13:30:00"):
            mainClass = MainClass()

        self.use_timezone("CET-1CEST,M3.5.0,M10.5.0/3")
        assert mainClass.strInstantiationDatetime == "26 décembre 2026, 14:30:00"
        assert mainClass.strLastModificationDatetime == "26 décembre 2026, 14:30:00"
        assert MainClass.get_str_datetime(datetime(2026, 7, 14, 12, 0, tzinfo=timezone.utc)) == "14 juillet 2026, 14:00:00"

    def test_old_data_without_timezone(self):
        """
            the data saved by the old versions of the core were in the local time of the computer, without timezone
        """
        self.use_timezone("CET-1CEST,M3.5.0,M10.5.0/3")
        oldData = self.mainClass.to_dict()
        oldData["instantiationDatetimeIsoFormat"] = "2026-12-26T14:30:00"
        oldData["lastModificationDatetimeIsoFormat"] = "2026-07-14T14:30:00"
        target = MainClass(readOnly=False)
        assert target.from_dict(oldData) == True

        for instance in [target, MainClass.__init_from_dict__(oldData), MainClass.__init_from_json__(json.dumps(oldData))]:
            assert instance.instantiationDatetimeIsoFormat == "2026-12-26T13:30:00+00:00"
            assert instance.lastModificationDatetimeIsoFormat == "2026-07-14T12:30:00+00:00"
            assert instance.strInstantiationDatetime == "26 décembre 2026, 14:30:00"

    def test_check_attribute_type_conformity(self):
        assert MainClass.check_attribute_type_conformity(10, int) == True
        assert MainClass.check_attribute_type_conformity("abc", str) == True
        assert MainClass.check_attribute_type_conformity(10, str) == False

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.mainClass.to_dict()
        createdObj = MainClass.__init_from_dict__(validDict)

        assert isinstance(createdObj, MainClass)
        assert createdObj.id == validDict["id"]
        assert createdObj.className == validDict["className"]
        assert createdObj.isConform == True

        with self.assertRaises(TypeError):
            MainClass.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            MainClass.__init_from_dict__({"id": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.mainClass.to_json()
        createdObj = MainClass.__init_from_json__(validJson)

        assert isinstance(createdObj, MainClass)
        assert createdObj.id == self.mainClass.id
        assert createdObj.isConform == True

        with self.assertRaises(TypeError):
            MainClass.__init_from_json__(False)

        with self.assertRaises(KeyError):
            MainClass.__init_from_json__(json.dumps({"id": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.mainClass.to_bytes()
        createdObj = MainClass.__init_from_bytes__(validBytes)

        assert isinstance(createdObj, MainClass)
        assert createdObj.id == self.mainClass.id
        assert createdObj.isConform == True

        with self.assertRaises(TypeError):
            MainClass.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            MainClass.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))


    def test_get_attributes_names(self):
        class CustomClass(MainClass):
            def __init__(self, zoneName: str = "", **attributes):
                MainClass.__init__(self, **attributes)

        class OtherClass(CustomClass):
            pass

        names = MainClass.get_attributes_names()

        assert names[0] == "id"
        assert "self" not in names
        assert len(names) == len(set(names)) == 16
        assert CustomClass.get_attributes_names() == ["zoneName", *names]
        assert OtherClass.get_attributes_names() == ["zoneName", *names]


    def test_get_restored_attributes_names(self):
        assert MainClass.get_restored_attributes_names() == []


    def test_restore_informations(self):
        data = self.mainClass.to_dict()

        # nothing to restore: the class does not change
        assert self.mainClass.restore_informations({"id": 99}) == True
        assert self.mainClass.to_dict() == data


    def test__init_from_dict__with_own_attributes(self):
        # like a mod: a new attribute, a datetime and an information searched by the class
        class CustomClass(MainClass):
            def __init__(self, zoneName: str = "", alarmDatetime: datetime = None, sensorPath: str = "", **attributes):
                MainClass.__init__(self, **attributes)
                self.zoneName = zoneName
                self.alarmDatetime = alarmDatetime
                self.sensorPath = sensorPath
                self.sensorValue = -1

                if sensorPath != "":
                    raise AssertionError("the sensor must not be read again")

            @staticmethod
            def get_restored_attributes_names():
                return ["sensorPath"]

            def restore_informations(self, data: dict):
                self.sensorPath = data["sensorPath"]
                self.sensorValue = data["sensorValue"]
                return True

            def to_dict(self, excludeChecksum: bool = False):
                return MainClass.to_dict(self, excludeChecksum) | {
                    "zoneName": self.zoneName,
                    "alarmDatetimeIsoFormat": self.alarmDatetime.isoformat(),
                    "sensorPath": self.sensorPath,
                    "sensorValue": self.sensorValue
                }

        alarmDatetime = datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        customObj = CustomClass(zoneName="garden", alarmDatetime=alarmDatetime, id=5)
        customObj.sensorPath = "/dev/sensor"
        customObj.sensorValue = 21

        for createdObj in (CustomClass.__init_from_dict__(customObj.to_dict()), CustomClass.__init_from_json__(customObj.to_json()), CustomClass.__init_from_bytes__(customObj.to_bytes())):
            assert type(createdObj) is CustomClass
            assert createdObj.zoneName == "garden"
            assert createdObj.alarmDatetime == alarmDatetime
            assert createdObj.sensorPath == "/dev/sensor"
            assert createdObj.sensorValue == 21
            assert createdObj.uuid == customObj.uuid

        for key in ("id", "zoneName", "sensorValue"):
            with self.assertRaises(KeyError):
                CustomClass.__init_from_dict__({name: value for name, value in customObj.to_dict().items() if name != key})


    ###properties###
    def test_id(self):
        assert self.mainClass.id == 1

    def test_id_setter(self):
        self.mainClass.id = 42
        assert self.mainClass.id == 42

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.id = 99
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.id = "invalid"

    def test_readOnly(self):
        assert self.mainClass.readOnly == False

    def test_readOnly_setter(self):
        self.mainClass.readOnly = True
        assert self.mainClass.readOnly == True

        with self.assertRaises(PermissionError):
            self.mainClass.readOnly = False
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.readOnly = "invalid"

    def test_instantiationDatetime(self):
        assert isinstance(self.mainClass.instantiationDatetime, datetime)

    def test_instantiationDatetime_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.instantiationDatetime = datetime.now()

    def test_classId(self):
        assert self.mainClass.classId == 10

    def test_classId_setter(self):
        self.mainClass.classId = 20
        assert self.mainClass.classId == 20

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.classId = 30
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.classId = "invalid"

    def test_classType(self):
        assert self.mainClass.classType == "testType"

    def test_classType_setter(self):
        self.mainClass.classType = "newType"
        assert self.mainClass.classType == "newType"

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.classType = "otherType"
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.classType = 123

    def test_classCode(self):
        assert self.mainClass.classCode == 0x10

    def test_classCode_setter(self):
        self.mainClass.classCode = 0x20
        assert self.mainClass.classCode == 0x20

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.classCode = 0x30
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.classCode = "invalid"

    def test_classLevel(self):
        assert self.mainClass.classLevel == 1

    def test_classLevel_setter(self):
        self.mainClass.classLevel = 3
        assert self.mainClass.classLevel == 3

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.classLevel = 1
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.classLevel = "invalid"

    def test_className(self):
        assert self.mainClass.className == "testName"

    def test_className_setter(self):
        self.mainClass.className = "newName"
        assert self.mainClass.className == "newName"

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.className = "otherName"
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.className = 123

    def test_classDescription(self):
        assert self.mainClass.classDescription == "testClassDescription"

    def test_classDescription_setter(self):
        self.mainClass.classDescription = "newDesc"
        assert self.mainClass.classDescription == "newDesc"

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.classDescription = "otherDesc"
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.classDescription = 123

    def test_instanceVersion(self):
        assert self.mainClass.instanceVersion == 1

    def test_instanceVersion_setter(self):
        self.mainClass.instanceVersion = 5
        assert self.mainClass.instanceVersion == 5

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.instanceVersion = 6
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.instanceVersion = "invalid"

    def test_lastModificationDatetime(self):
        assert isinstance(self.mainClass.lastModificationDatetime, datetime)

    def test_lastModificationDatetime_setter(self):
        now = datetime.now(timezone.utc)
        self.mainClass.lastModificationDatetime = now
        assert self.mainClass.lastModificationDatetime == now

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.lastModificationDatetime = now
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.lastModificationDatetime = "invalid"

    def test_description(self):
        assert self.mainClass.description == "testDescription"

    def test_description_setter(self):
        self.mainClass.description = "updatedDesc"
        assert self.mainClass.description == "updatedDesc"

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.description = "other"
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.description = 123

    def test_extraData(self):
        assert self.mainClass.extraData == {"key": "value"}

    def test_extraData_setter(self):
        self.mainClass.extraData = {"a": 1}
        assert self.mainClass.extraData == {"a": 1}

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.extraData = {}
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.extraData = "invalid"

    def test_tags(self):
        assert self.mainClass.tags == ["tag1"]

    def test_tags_setter(self):
        self.mainClass.tags = ["t1", "t2"]
        assert self.mainClass.tags == ["t1", "t2"]

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.tags = []
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.tags = "invalid"

    def test_sourceName(self):
        assert self.mainClass.sourceName == "testSource"

    def test_sourceName_setter(self):
        self.mainClass.sourceName = "newSource"
        assert self.mainClass.sourceName == "newSource"

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.sourceName = "other"
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.sourceName = 123

    def test_timeToLive(self):
        assert self.mainClass.timeToLive == 60

    def test_timeToLive_setter(self):
        self.mainClass.timeToLive = 120
        assert self.mainClass.timeToLive == 120

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.timeToLive = 10
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.timeToLive = "invalid"

    def test_priority(self):
        assert self.mainClass.priority == 2

    def test_priority_setter(self):
        self.mainClass.priority = 3
        assert self.mainClass.priority == 3

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.priority = 1
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.priority = "invalid"

    def test_checksum(self):
        assert isinstance(self.mainClass.checksum, str)
        assert len(self.mainClass.checksum) == 64

    def test_checksum_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.checksum = "abc"

    def test_isActive(self):
        assert self.mainClass.isActive == True

    def test_isActive_setter(self):
        self.mainClass.isActive = False
        assert self.mainClass.isActive == False

        self.mainClass._readOnly = True
        with self.assertRaises(PermissionError):
            self.mainClass.isActive = True
        self.mainClass._readOnly = False

        with self.assertRaises(TypeError):
            self.mainClass.isActive = "invalid"

    def test_isConform(self):
        assert self.mainClass.isConform == True

    def test_isConform_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.isConform = False

    @freeze_time("0001-01-01 01:01:01")
    def test_isExpired(self):
        assert self.mainClass.isExpired == False

        self.mainClass.lastModificationDatetime = datetime.now(timezone.utc) - timedelta(seconds=120)
        assert self.mainClass.isExpired == True

    def test_isExpired_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.isExpired = True

    def test_uuid(self):
        assert isinstance(self.mainClass.uuid, str)
        assert len(self.mainClass.uuid) > 0

    def test_uuid_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.uuid = "abc"

    def test_strInstantiationDatetime(self):
        assert isinstance(self.mainClass.strInstantiationDatetime, str)

        # local hour: it must not be written as a UTC hour ("TU" in french)
        with mock.patch.object(self.mainClass, "_instantiationDatetime", new=datetime(2026, 12, 26, 14, 30)):
            assert self.mainClass.strInstantiationDatetime == "26 décembre 2026, 14:30:00"

    def test_strInstantiationDatetime_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.strInstantiationDatetime = "abc"

    def test_strLastModificationDatetime(self):
        assert isinstance(self.mainClass.strLastModificationDatetime, str)

        # local hour: it must not be written as a UTC hour ("TU" in french)
        with mock.patch.object(self.mainClass, "_lastModificationDatetime", new=datetime(2026, 12, 26, 14, 30)):
            assert self.mainClass.strLastModificationDatetime == "26 décembre 2026, 14:30:00"

    def test_get_str_datetime(self):
        assert MainClass.get_str_datetime(datetime(2026, 12, 26, 14, 30)) == "26 décembre 2026, 14:30:00"

        # the timezone is only written when the datetime really contains it
        tokyoDatetime = datetime(2026, 12, 26, 14, 30, tzinfo=timezone(timedelta(hours=9)))
        assert MainClass.get_str_datetime(tokyoDatetime) == "26 décembre 2026, 14:30:00 +0900"

        with patch("classes.mainClass.LANGUAGE", "en"):
            assert "December 26, 2026" in MainClass.get_str_datetime(datetime(2026, 12, 26, 14, 30))
            assert "UTC" not in MainClass.get_str_datetime(datetime(2026, 12, 26, 14, 30))

    def test_strLastModificationDatetime_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.strLastModificationDatetime = "abc"

    def test_instantiationDatetimeIsoFormat(self):
        assert isinstance(self.mainClass.instantiationDatetimeIsoFormat, str)

    def test_instantiationDatetimeIsoFormat_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.instantiationDatetimeIsoFormat = "abc"

    def test_lastModificationDatetimeIsoFormat(self):
        assert isinstance(self.mainClass.lastModificationDatetimeIsoFormat, str)

    def test_lastModificationDatetimeIsoFormat_setter(self):
        with self.assertRaises(PermissionError):
            self.mainClass.lastModificationDatetimeIsoFormat = "abc"

    ###methods###
    """check methods"""
    def test_check_id_conformity(self):
        assert self.mainClass.check_id_conformity() == True
        with mock.patch.object(self.mainClass, "_id", new="bad"):
            assert self.mainClass.check_id_conformity() == False

    def test_check_readOnly_conformity(self):
        assert self.mainClass.check_readOnly_conformity() == True
        with mock.patch.object(self.mainClass, "_readOnly", new="bad"):
            assert self.mainClass.check_readOnly_conformity() == False

    def test_check_instantiationDatetime_conformity(self):
        assert self.mainClass.check_instantiationDatetime_conformity() == True
        with mock.patch.object(self.mainClass, "_instantiationDatetime", new="bad"):
            assert self.mainClass.check_instantiationDatetime_conformity() == False

    def test_check_classId_conformity(self):
        assert self.mainClass.check_classId_conformity() == True
        with mock.patch.object(self.mainClass, "_classId", new="bad"):
            assert self.mainClass.check_classId_conformity() == False

    def test_check_classType_conformity(self):
        assert self.mainClass.check_classType_conformity() == True
        with mock.patch.object(self.mainClass, "_classType", new=123):
            assert self.mainClass.check_classType_conformity() == False

    def test_check_classCode_conformity(self):
        assert self.mainClass.check_classCode_conformity() == True
        with mock.patch.object(self.mainClass, "_classCode", new="bad"):
            assert self.mainClass.check_classCode_conformity() == False

    def test_check_classLevel_conformity(self):
        assert self.mainClass.check_classLevel_conformity() == True
        with mock.patch.object(self.mainClass, "_classLevel", new="bad"):
            assert self.mainClass.check_classLevel_conformity() == False

    def test_check_className_conformity(self):
        assert self.mainClass.check_className_conformity() == True
        with mock.patch.object(self.mainClass, "_className", new=123):
            assert self.mainClass.check_className_conformity() == False

    def test_check_classDescription_conformity(self):
        assert self.mainClass.check_classDescription_conformity() == True
        with mock.patch.object(self.mainClass, "_classDescription", new=123):
            assert self.mainClass.check_classDescription_conformity() == False

    def test_check_instanceVersion_conformity(self):
        assert self.mainClass.check_instanceVersion_conformity() == True
        with mock.patch.object(self.mainClass, "_instanceVersion", new="bad"):
            assert self.mainClass.check_instanceVersion_conformity() == False

    def test_check_lastModificationDatetime_conformity(self):
        assert self.mainClass.check_lastModificationDatetime_conformity() == True
        with mock.patch.object(self.mainClass, "_lastModificationDatetime", new="bad"):
            assert self.mainClass.check_lastModificationDatetime_conformity() == False

    def test_check_description_conformity(self):
        assert self.mainClass.check_description_conformity() == True
        with mock.patch.object(self.mainClass, "_description", new=123):
            assert self.mainClass.check_description_conformity() == False

    def test_check_extraData_conformity(self):
        assert self.mainClass.check_extraData_conformity() == True
        with mock.patch.object(self.mainClass, "_extraData", new="bad"):
            assert self.mainClass.check_extraData_conformity() == False

    def test_check_tags_conformity(self):
        assert self.mainClass.check_tags_conformity() == True
        with mock.patch.object(self.mainClass, "_tags", new="bad"):
            assert self.mainClass.check_tags_conformity() == False

    def test_check_sourceName_conformity(self):
        assert self.mainClass.check_sourceName_conformity() == True
        with mock.patch.object(self.mainClass, "_sourceName", new=123):
            assert self.mainClass.check_sourceName_conformity() == False

    def test_check_timeToLive_conformity(self):
        assert self.mainClass.check_timeToLive_conformity() == True
        with mock.patch.object(self.mainClass, "_timeToLive", new="bad"):
            assert self.mainClass.check_timeToLive_conformity() == False

    def test_check_priority_conformity(self):
        assert self.mainClass.check_priority_conformity() == True
        with mock.patch.object(self.mainClass, "_priority", new="bad"):
            assert self.mainClass.check_priority_conformity() == False

    def test_check_checksum_conformity(self):
        assert self.mainClass.check_checksum_conformity() == True
        with patch.object(MainClass, 'checksum', new_callable=mock.PropertyMock, return_value=123):
            assert self.mainClass.check_checksum_conformity() == False

    def test_check_isActive_conformity(self):
        assert self.mainClass.check_isActive_conformity() == True
        with mock.patch.object(self.mainClass, "_isActive", new="bad"):
            assert self.mainClass.check_isActive_conformity() == False

    def test_check_isConform_conformity(self):
        assert self.mainClass.check_isConform_conformity() == True
        with patch.object(self.mainClass, 'check_conformity', return_value="bad"):
            assert self.mainClass.check_isConform_conformity() == False

    def test_check_isExpired_conformity(self):
        assert self.mainClass.check_isExpired_conformity() == True
        with patch.object(MainClass, 'isExpired', new_callable=mock.PropertyMock, return_value="bad"):
            assert self.mainClass.check_isExpired_conformity() == False

    def test_check_uuid_conformity(self):
        assert self.mainClass.check_uuid_conformity() == True
        with mock.patch.object(self.mainClass, "_uuid", new=123):
            assert self.mainClass.check_uuid_conformity() == False

    def test_check_strInstantiationDatetime_conformity(self):
        assert self.mainClass.check_strInstantiationDatetime_conformity() == True
        with patch.object(MainClass, 'strInstantiationDatetime', new_callable=mock.PropertyMock, return_value=123):
            assert self.mainClass.check_strInstantiationDatetime_conformity() == False

    def test_check_strLastModificationDatetime_conformity(self):
        assert self.mainClass.check_strLastModificationDatetime_conformity() == True
        with patch.object(MainClass, 'strLastModificationDatetime', new_callable=mock.PropertyMock, return_value=123):
            assert self.mainClass.check_strLastModificationDatetime_conformity() == False

    def test_check_instantiationDatetimeIsoFormat_conformity(self):
        assert self.mainClass.check_instantiationDatetimeIsoFormat_conformity() == True
        with patch.object(MainClass, 'instantiationDatetimeIsoFormat', new_callable=mock.PropertyMock, return_value=123):
            assert self.mainClass.check_instantiationDatetimeIsoFormat_conformity() == False

    def test_check_lastModificationDatetimeIsoFormat_conformity(self):
        assert self.mainClass.check_lastModificationDatetimeIsoFormat_conformity() == True
        with patch.object(MainClass, 'lastModificationDatetimeIsoFormat', new_callable=mock.PropertyMock, return_value=123):
            assert self.mainClass.check_lastModificationDatetimeIsoFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.mainClass.check_attributes_conformity() == True
        with patch.object(self.mainClass, 'check_id_conformity', return_value=False):
            assert self.mainClass.check_attributes_conformity() == False

    def test_check_conformity(self):
        assert self.mainClass.check_conformity() == True
        with patch.object(self.mainClass, 'check_attributes_conformity', return_value=False):
            assert self.mainClass.check_conformity() == False


    """have methods"""
    def test_have_tag(self):
        assert self.mainClass.have_tag("tag1") == True
        assert self.mainClass.have_tag("tag2") == False
        assert self.mainClass.have_tag(123) == False

    """add methods"""
    def test_add_tag(self):
        assert self.mainClass.add_tag("tag2") == True
        assert self.mainClass.have_tag("tag2") == True
        assert self.mainClass.add_tag("tag2") == False
        assert self.mainClass.add_tag(123) == False

        self.mainClass._readOnly = True
        assert self.mainClass.add_tag("tag3") == False
        self.mainClass._readOnly = False

    """remove methods"""
    def test_remove_tag(self):
        assert self.mainClass.remove_tag("tag1") == True
        assert self.mainClass.have_tag("tag1") == False
        assert self.mainClass.remove_tag("tag1") == False
        assert self.mainClass.remove_tag(123) == False

        self.mainClass._readOnly = True
        assert self.mainClass.remove_tag("tag1") == False
        self.mainClass._readOnly = False


    """reset methods"""
    def test_reset_timeToLive(self):
        assert self.mainClass.reset_timeToLive() == True

        self.mainClass._readOnly = True
        assert self.mainClass.reset_timeToLive() == False
        self.mainClass._readOnly = False


    """lock methods"""
    def test_lock(self):
        assert self.mainClass.lock() == True
        assert self.mainClass.readOnly == True
        assert self.mainClass.lock() == False
        self.mainClass._readOnly = False

    def test_unlock(self):
        assert self.mainClass.unlock() == False
        self.mainClass._readOnly = True
        assert self.mainClass.unlock() == True
        assert self.mainClass.readOnly == False


    """update methods"""

    @freeze_time("0001-01-01 01:01:01")
    def test_update(self):
        newDatetime = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
        updateData = {
            "id": 99,
            "classId": 20,
            "classType": "updatedType",
            "classCode": 0x20,
            "classLevel": 3,
            "className": "updatedName",
            "classDescription": "updatedClassDescription",
            "description": "updatedDescription",
            "extraData": {"updatedKey": "updatedValue"},
            "isActive": False,
            "tags": ["updatedTag1", "updatedTag2"],
            "sourceName": "updatedSource",
            "timeToLive": 120,
            "priority": 3,
            "unknownKey": "ignoredValue",
            "instanceVersion": 10,
            "lastModificationDatetime": newDatetime
        }

        assert self.mainClass.update(updateData) == True
        assert self.mainClass.id == 99
        assert self.mainClass.classId == 20
        assert self.mainClass.classType == "updatedType"
        assert self.mainClass.classCode == 0x20
        assert self.mainClass.classLevel == 3
        assert self.mainClass.className == "updatedName"
        assert self.mainClass.classDescription == "updatedClassDescription"
        assert self.mainClass.description == "updatedDescription"
        assert self.mainClass.extraData == {"updatedKey": "updatedValue"}
        assert self.mainClass.isActive == False
        assert self.mainClass.tags == ["updatedTag1", "updatedTag2"]
        assert self.mainClass.sourceName == "updatedSource"
        assert self.mainClass.timeToLive == 120
        assert self.mainClass.priority == 3
        assert self.mainClass.instanceVersion == 10
        assert self.mainClass.lastModificationDatetime == newDatetime

        # test update avec readOnly + instanceVersion
        assert self.mainClass.update({"instanceVersion": 15, "readOnly": True}) == True
        assert self.mainClass.instanceVersion == 15
        assert self.mainClass.readOnly == True

        # test if detect class was on readOnly
        assert self.mainClass.update({"id": 100}) == False
        self.mainClass._readOnly = False

        # test if detect bad parameter
        assert self.mainClass.update(False) == False

        # test if only unknown keys are passed
        assert self.mainClass.update({"unknownOnly": 123}) == False

    def test_update_lastModificationDatetime(self):
        oldDatetime = self.mainClass.lastModificationDatetime
        with freeze_time("0002-01-01 01:01:01"):
            self.mainClass.update_lastModificationDatetime()
            assert self.mainClass.lastModificationDatetime > oldDatetime

    def test_update_instanceVersion(self):
        oldVersion = self.mainClass.instanceVersion
        self.mainClass.update_instanceVersion()
        assert self.mainClass.instanceVersion == oldVersion + 1

    def test_update_update_informations(self):
        oldVersion = self.mainClass.instanceVersion
        oldDatetime = self.mainClass.lastModificationDatetime
        with freeze_time("0002-01-01 01:01:01"):
            self.mainClass.update_update_informations()
            assert self.mainClass.instanceVersion == oldVersion + 1
            assert self.mainClass.lastModificationDatetime > oldDatetime


    """gestion methods"""
    def test_activate(self):
        self.mainClass._isActive = False
        assert self.mainClass.activate() == True
        assert self.mainClass.isActive == True

        self.mainClass._readOnly = True
        assert self.mainClass.activate() == False
        self.mainClass._readOnly = False

    def test_disable(self):
        assert self.mainClass.disable() == True
        assert self.mainClass.isActive == False

        self.mainClass._readOnly = True
        assert self.mainClass.disable() == False
        self.mainClass._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.mainClass.to_dict()
        assert data["id"] == 1
        assert data["className"] == "testName"
        assert "checksum" in data

        dataNoChecksum = self.mainClass.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.mainClass, 'check_conformity', return_value=False):
            assert self.mainClass.to_dict() == {}

    def test_from_dict(self):
        data = self.mainClass.to_dict()
        data["id"] = 77
        assert self.mainClass.from_dict(data) == True
        assert self.mainClass.id == 77

        assert self.mainClass.from_dict(False) == False
        assert self.mainClass.from_dict({"bad": "dict"}) == False

        # a bad value is refused and the class does not change
        checksum = self.mainClass.checksum

        for key, badValue in [("uuid", 42), ("uuid", None), ("instanceVersion", "1"), ("instanceVersion", None)]:
            badData = data.copy()
            badData[key] = badValue
            assert self.mainClass.from_dict(badData) == False
            assert self.mainClass.isConform == True
            assert self.mainClass.checksum == checksum

        self.mainClass._readOnly = True
        assert self.mainClass.from_dict(data) == False
        self.mainClass._readOnly = False

    def test_to_json(self):
        jsonData = self.mainClass.to_json()
        parsed = json.loads(jsonData)
        assert parsed["id"] == 1
        assert parsed["className"] == "testName"

        with patch.object(self.mainClass, 'check_conformity', return_value=False):
            assert self.mainClass.to_json() == json.dumps({})

    def test_from_json(self):
        jsonData = self.mainClass.to_json()
        newObj = MainClass(readOnly=False)
        assert newObj.from_json(jsonData) == True
        assert newObj.id == self.mainClass.id

        assert newObj.from_json("invalid_json") == False

        newObj._readOnly = True
        assert newObj.from_json(jsonData) == False
        newObj._readOnly = False

    def test_to_bytes(self):
        bytesData = self.mainClass.to_bytes()
        assert isinstance(bytesData, bytes)
        parsed = json.loads(bytesData.decode(BYTES_ENCODING))
        assert parsed["id"] == 1

        with patch.object(self.mainClass, 'to_json', side_effect=Exception("encode error")):
            assert self.mainClass.to_bytes() == json.dumps({}).encode(BYTES_ENCODING)

        with patch.object(self.mainClass, 'check_conformity', return_value=False):
            assert self.mainClass.to_bytes() == json.dumps({}).encode(BYTES_ENCODING)

    def test_from_bytes(self):
        bytesData = self.mainClass.to_bytes()
        newObj = MainClass(readOnly=False)
        assert newObj.from_bytes(bytesData) == True
        assert newObj.id == self.mainClass.id

        assert newObj.from_bytes("not_bytes") == False
        assert newObj.from_bytes(b"invalid_json") == False

        newObj._readOnly = True
        assert newObj.from_bytes(bytesData) == False
        newObj._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.mainClass)
        assert "id: 1" in strOutput
        assert "className: testName" in strOutput

        with patch.object(self.mainClass, 'check_conformity', return_value=False):
            assert str(self.mainClass) == "class not conform"

    def test___repr__(self):
        reprOutput = repr(self.mainClass)
        assert "testName debug" in reprOutput
        assert "id: 1" in reprOutput

    def test___eq__(self):
        clonedObj = self.mainClass.clone()
        assert (self.mainClass == clonedObj) == False

        clonedObj._uuid = self.mainClass.uuid
        clonedObj._instantiationDatetime = self.mainClass.instantiationDatetime
        clonedObj._lastModificationDatetime = self.mainClass.lastModificationDatetime
        assert (self.mainClass == clonedObj) == True
        assert (self.mainClass == "not_a_mainclass") == False

    def test___ne__(self):
        clonedObj = self.mainClass.clone()
        assert (self.mainClass != clonedObj) == True

        clonedObj._uuid = self.mainClass.uuid
        clonedObj._instantiationDatetime = self.mainClass.instantiationDatetime
        clonedObj._lastModificationDatetime = self.mainClass.lastModificationDatetime
        assert (self.mainClass != clonedObj) == False

    def test_diff(self):
        clonedObj = self.mainClass.clone()
        clonedObj._uuid = self.mainClass.uuid
        clonedObj._instantiationDatetime = self.mainClass.instantiationDatetime
        clonedObj._lastModificationDatetime = self.mainClass.lastModificationDatetime
        assert self.mainClass.diff(clonedObj) == {}

        clonedObj.id = 555
        differences = self.mainClass.diff(clonedObj)
        assert "id" in differences
        assert differences["id"] == {"old": 1, "new": 555}
        assert self.mainClass.diff("not_a_mainclass") == {}

    def test_clone(self):
        clonedObj = self.mainClass.clone()
        assert isinstance(clonedObj, MainClass)
        assert clonedObj.id == self.mainClass.id
        assert clonedObj.uuid != self.mainClass.uuid

        lockedClone = self.mainClass.clone(readOnly=True)
        assert lockedClone.readOnly == True

        with self.assertRaises(TypeError):
            self.mainClass.clone(readOnly="bad_bool")

        with patch.object(self.mainClass, 'check_conformity', return_value=False):
            assert self.mainClass.clone() == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return MainClass(
            id=1,
            classType="mainClass_identity",
            description="instance of main class_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="mainClass_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class of the core_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                MainClass.__init_from_dict__(instance.to_dict()),
                MainClass.__init_from_json__(instance.to_json()),
                MainClass.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_extraData(self):
        data = {"audit": {"history": [1]}}
        instance = MainClass(extraData=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.extraData["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.extraData = data
        data["audit"]["history"].append(2)
        assert instance.extraData["audit"]["history"] == [1]
