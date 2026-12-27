"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileReadability
    target = JsonFileTarget()
    mothers = (FailedCheckFileReadability, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check json file readability error"
    }
