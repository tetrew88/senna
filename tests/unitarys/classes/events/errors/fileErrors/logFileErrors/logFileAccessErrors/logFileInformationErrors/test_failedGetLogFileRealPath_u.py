"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileRealPath
    target = LogFileTarget()
    mothers = (FailedGetFileRealPath, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get log file real path error"
    }
