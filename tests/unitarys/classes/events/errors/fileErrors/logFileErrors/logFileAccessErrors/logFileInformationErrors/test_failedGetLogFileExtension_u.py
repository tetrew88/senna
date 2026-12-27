"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileExtension
    target = LogFileTarget()
    mothers = (FailedGetFileExtension, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get log file extension error"
    }
