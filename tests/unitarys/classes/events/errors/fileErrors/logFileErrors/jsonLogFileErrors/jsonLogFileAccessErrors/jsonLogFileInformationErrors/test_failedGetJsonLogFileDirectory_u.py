"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileDirectory
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileDirectory, FailedGetLogFileDirectory, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file directory error"
    }
