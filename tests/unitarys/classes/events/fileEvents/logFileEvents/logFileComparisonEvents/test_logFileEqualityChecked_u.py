"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_logFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the LogFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = LogFileEqualityChecked
    target = LogFileTarget()
    mothers = (FileEqualityChecked, LogFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonEvent",
        "event": "log file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file equality checked event",
        "classDescription": "class contained all basic information/functinality of a log file equality checked event"
    }
