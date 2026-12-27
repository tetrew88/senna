"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileDirectory
    target = LogFileTarget()
    mothers = (FailedGetFileDirectory, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get log file directory error"
    }
