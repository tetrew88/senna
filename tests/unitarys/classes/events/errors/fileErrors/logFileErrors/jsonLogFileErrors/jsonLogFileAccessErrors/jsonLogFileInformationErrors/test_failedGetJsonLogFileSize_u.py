"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileSize
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileSize, FailedGetLogFileSize, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file size error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file size error"
    }
