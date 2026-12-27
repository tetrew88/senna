"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonFileWritability
    target = JsonFileTarget()
    mothers = (FailedCheckFileWritability, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileInformationError",
        "event": "failed check json file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check json file writability error"
    }
