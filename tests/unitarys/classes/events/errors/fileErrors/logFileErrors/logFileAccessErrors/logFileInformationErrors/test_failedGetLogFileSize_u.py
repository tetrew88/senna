"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileSize
    target = LogFileTarget()
    mothers = (FailedGetFileSize, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file size error",
        "classDescription": "class contained all basic information/functinality of a failed get log file size error"
    }
