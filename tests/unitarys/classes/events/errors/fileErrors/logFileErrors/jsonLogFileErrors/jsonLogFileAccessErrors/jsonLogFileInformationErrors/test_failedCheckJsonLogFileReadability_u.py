"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileReadability
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileReadability, FailedCheckLogFileReadability, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file readability error"
    }
