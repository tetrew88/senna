"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileWritability
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileWritability, FailedCheckConfigFileWritability, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file writability error"
    }
