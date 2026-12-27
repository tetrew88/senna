"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileRealPath
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileRealPath, FailedGetLogFileRealPath, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file real path error"
    }
