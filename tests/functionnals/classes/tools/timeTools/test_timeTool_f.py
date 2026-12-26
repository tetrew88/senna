"""extra import"""
import json
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock
from freezegun import freeze_time

"""core imports"""
from classes.tools.timeTools.timeTool import *

class Test_timeTool_f(unittest.TestCase):
    """
        functional testing class of the TimeTool

            test scenarios:
                1. Exchange of a datetime between two computers (local -> iso UTC -> local)
                2. Reminder workflow (parse -> add duration -> compare -> text)
                3. Monthly deadlines of a year
                4. Real measure of a duration
                5. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                6. Data integrity & checksum verification across transfers
                7. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 3201,
            "toolId": 102,
            "toolType": "timeTool",
            "toolName": "TimeTool",
            "toolVersion": "1.0.0",
            "toolConfig": {"language": "fr"},
            "readOnly": False,
            "classType": "TimeTool",
            "description": "Time utility tool",
            "extraData": {"subsystem": "clock"},
            "classId": 301,
            "classLevel": 2,
            "classCode": 0x801,
            "className": "TimeTool",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "TimeTool class",
            "tags": ["tool", "time", "clock"],
            "sourceName": "senna_kernel",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_exchange_between_computers(self):
        meeting = TimeTool.custom_format_to_datetime("26/12/2026 14:30", "%d/%m/%Y %H:%M")
        message = json.dumps({"meeting": TimeTool.datetime_to_iso_format(meeting, useUtc=True)})

        # the receiver is in Tokyo: the text contains the timezone, the moment is the same
        receivedMeeting = TimeTool.iso_format_to_datetime(json.loads(message)["meeting"])
        assert receivedMeeting == meeting

        with mock.patch.object(TimeTool, "get_timezone", return_value=timezone(timedelta(hours=9))):
            tokyoMeeting = TimeTool.convert_to_timezone(receivedMeeting, "Asia/Tokyo")
            assert TimeTool.get_seconds_between(meeting, tokyoMeeting) == 0
            assert TimeTool.convert_from_timezone(tokyoMeeting, "Asia/Tokyo") == meeting

    def test_scenario_reminder(self):
        created = TimeTool.iso_format_to_datetime("2026-12-26T14:30:00")
        reminder = TimeTool.add_duration(created, days=2, hours=1)

        assert reminder == datetime(2026, 12, 28, 15, 30)
        assert TimeTool.get_day_name(reminder, language="fr") == "lundi"
        assert TimeTool.is_same_day(created, reminder) == False
        assert TimeTool.is_between(reminder, created, TimeTool.get_end_of_day(reminder)) == True
        assert TimeTool.get_relative_text(reminder, created, language="fr") == "dans 2 jours"

        duration = TimeTool.split_duration(TimeTool.get_seconds_between(created, reminder))
        assert (duration["days"], duration["hours"]) == (2, 1)

    def test_scenario_monthly_deadlines(self):
        firstDeadline = datetime(2028, 1, 31, 9, 0)
        deadlines = [TimeTool.add_months(firstDeadline, month) for month in range(12)]

        # always the last day of the month, 2028 is a leap year
        assert [deadline.day for deadline in deadlines] == [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        assert [deadline.month for deadline in deadlines] == list(range(1, 13))

    def test_scenario_real_measure(self):
        chronometerStart = TimeTool.start_chronometer()
        assert TimeTool.wait(0.05) == True

        firstRead = TimeTool.read_chronometer(chronometerStart)
        secondRead = TimeTool.read_chronometer(chronometerStart)

        # the clock of Windows can be less precise than the clock of the other systems
        assert firstRead > 0.03
        assert secondRead >= firstRead

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceTool = TimeTool(**self.baseData)

        exportedDict = sourceTool.to_dict()
        exportedJson = sourceTool.to_json()
        exportedBytes = sourceTool.to_bytes()

        fromDictTool = TimeTool.__init_from_dict__(exportedDict)
        fromJsonTool = TimeTool.__init_from_json__(exportedJson)
        fromBytesTool = TimeTool.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictTool, fromJsonTool, fromBytesTool):
            assert isinstance(reconstructed, TimeTool)
            assert isinstance(reconstructed, Tool)
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.uuid == sourceTool.uuid
            assert reconstructed.isConform == True
            assert reconstructed.toolName == "TimeTool"

        targetTool = TimeTool(readOnly=False)
        assert targetTool.from_bytes(exportedBytes) == True
        assert targetTool == sourceTool

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        tool = TimeTool(**self.baseData)
        transmittedDict = tool.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedTool = TimeTool(readOnly=False)
        assert receivedTool.from_dict(transmittedDict) == True
        assert receivedTool.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["toolVersion"] = "9.9.9"
        tamperedTool = TimeTool(readOnly=False)
        assert tamperedTool.from_dict(tamperedDict) == True
        assert tamperedTool.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = TimeTool(**self.baseData)
            cloneTool = original.clone(readOnly=False)

            assert cloneTool.uuid != original.uuid
            assert cloneTool != original

            cloneTool._uuid = original.uuid
            cloneTool._instantiationDatetime = original.instantiationDatetime
            cloneTool._lastModificationDatetime = original.lastModificationDatetime
            assert cloneTool == original
            assert original.diff(cloneTool) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneTool.toolVersion = "1.1.0"
            differences = original.diff(cloneTool)
            assert differences["toolVersion"] == {"old": "1.0.0", "new": "1.1.0"}
