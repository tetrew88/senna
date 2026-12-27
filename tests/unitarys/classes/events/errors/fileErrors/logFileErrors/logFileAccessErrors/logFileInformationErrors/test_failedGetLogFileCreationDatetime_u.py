"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileCreationDatetime
    target = LogFileTarget()
    mothers = (FailedGetFileCreationDatetime, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get log file creation datetime error"
    }
