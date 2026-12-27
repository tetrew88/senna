"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileExecutability
    target = JsonFileTarget()
    mothers = (FailedCheckFileExecutability, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check json file executability error"
    }
