"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileName
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileName, FailedGetLogFileName, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file name error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file name error"
    }
