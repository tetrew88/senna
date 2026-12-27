"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileExecutability
    target = ConfigFileTarget()
    mothers = (FailedCheckFileExecutability, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check config file executability error"
    }
