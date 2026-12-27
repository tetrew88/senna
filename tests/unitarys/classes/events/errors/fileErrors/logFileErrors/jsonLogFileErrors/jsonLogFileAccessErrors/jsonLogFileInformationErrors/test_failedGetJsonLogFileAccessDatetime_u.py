"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileAccessDatetime
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileAccessDatetime, FailedGetLogFileAccessDatetime, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file access datetime error"
    }
