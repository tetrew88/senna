"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFilePermissions
    target = LogFileTarget()
    mothers = (FailedGetFilePermissions, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get log file permissions error"
    }
