"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_jsonLogFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = JsonLogFileEqualityChecked
    target = JsonLogFileTarget()
    acceptedComparedClasses = [JsonFile]
    mothers = (JsonFileEqualityChecked, LogFileEqualityChecked, JsonLogFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonEvent",
        "event": "json log file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file equality checked event",
        "classDescription": "class contained all basic information/functinality of a json log file equality checked event"
    }
