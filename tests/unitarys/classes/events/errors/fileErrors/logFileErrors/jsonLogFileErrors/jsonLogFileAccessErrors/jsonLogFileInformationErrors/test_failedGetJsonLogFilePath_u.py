"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFilePath
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFilePath, FailedGetLogFilePath, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file path error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file path error"
    }
