"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFilePath
    target = LogFileTarget()
    mothers = (FailedGetFilePath, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file path error",
        "classDescription": "class contained all basic information/functinality of a failed get log file path error"
    }
