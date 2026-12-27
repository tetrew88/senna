"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileCreationDatetime
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileCreationDatetime, FailedGetLogFileCreationDatetime, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file creation datetime error"
    }
