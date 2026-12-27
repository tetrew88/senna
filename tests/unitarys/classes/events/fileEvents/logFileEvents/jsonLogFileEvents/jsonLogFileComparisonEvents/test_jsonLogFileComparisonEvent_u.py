"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_jsonLogFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonLogFileComparisonEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileComparisonEvent, LogFileComparisonEvent, JsonLogFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonEvent",
        "event": "json log file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file comparison event",
        "classDescription": "class contained all basic information/functinality of a json log file comparison event"
    }
