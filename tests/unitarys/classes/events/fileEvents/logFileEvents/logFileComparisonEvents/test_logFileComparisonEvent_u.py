"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_logFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the LogFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = LogFileComparisonEvent
    target = LogFileTarget()
    mothers = (FileComparisonEvent, LogFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonEvent",
        "event": "log file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file comparison event",
        "classDescription": "class contained all basic information/functinality of a log file comparison event"
    }
