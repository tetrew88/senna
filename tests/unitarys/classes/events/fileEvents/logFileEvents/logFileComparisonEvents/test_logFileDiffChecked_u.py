"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_logFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the LogFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = LogFileDiffChecked
    target = LogFileTarget()
    mothers = (FileDiffChecked, LogFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonEvent",
        "event": "log file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file diff checked event",
        "classDescription": "class contained all basic information/functinality of a log file diff checked event"
    }
