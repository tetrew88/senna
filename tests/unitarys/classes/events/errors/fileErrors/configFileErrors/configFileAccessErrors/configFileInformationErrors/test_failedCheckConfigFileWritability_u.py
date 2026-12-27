"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileWritability
    target = ConfigFileTarget()
    mothers = (FailedCheckFileWritability, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check config file writability error"
    }
