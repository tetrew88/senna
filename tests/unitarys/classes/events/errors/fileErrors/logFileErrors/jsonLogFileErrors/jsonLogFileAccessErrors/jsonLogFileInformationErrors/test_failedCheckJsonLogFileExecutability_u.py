"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileExecutability
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileExecutability, FailedCheckLogFileExecutability, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file executability error"
    }
