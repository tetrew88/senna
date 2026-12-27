"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFilePermissions
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFilePermissions, FailedGetLogFilePermissions, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file permissions error"
    }
