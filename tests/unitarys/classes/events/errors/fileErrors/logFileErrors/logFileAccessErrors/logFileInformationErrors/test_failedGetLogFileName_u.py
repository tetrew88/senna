"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileName
    target = LogFileTarget()
    mothers = (FailedGetFileName, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file name error",
        "classDescription": "class contained all basic information/functinality of a failed get log file name error"
    }
