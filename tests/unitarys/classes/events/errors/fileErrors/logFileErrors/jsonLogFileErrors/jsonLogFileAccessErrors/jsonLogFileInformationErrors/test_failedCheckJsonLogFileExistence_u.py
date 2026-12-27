"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileExistence
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileExistence, FailedCheckLogFileExistence, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file existence error"
    }
