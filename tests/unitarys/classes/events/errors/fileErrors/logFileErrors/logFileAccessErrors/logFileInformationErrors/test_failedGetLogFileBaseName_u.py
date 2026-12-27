"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileBaseName
    target = LogFileTarget()
    mothers = (FailedGetFileBaseName, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get log file base name error"
    }
