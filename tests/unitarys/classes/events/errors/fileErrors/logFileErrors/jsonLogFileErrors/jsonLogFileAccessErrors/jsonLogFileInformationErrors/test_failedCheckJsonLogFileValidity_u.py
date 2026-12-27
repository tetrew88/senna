"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileValidity
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileValidity, FailedCheckLogFileValidity, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file validity error"
    }
