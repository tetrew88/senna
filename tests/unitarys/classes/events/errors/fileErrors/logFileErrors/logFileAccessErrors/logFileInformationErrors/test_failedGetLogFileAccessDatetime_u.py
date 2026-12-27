"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileAccessDatetime
    target = LogFileTarget()
    mothers = (FailedGetFileAccessDatetime, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get log file access datetime error"
    }
