"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileReadability
    target = ConfigFileTarget()
    mothers = (FailedCheckFileReadability, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check config file readability error"
    }
