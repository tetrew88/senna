"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileValidity
    target = ConfigFileTarget()
    mothers = (ConfigFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check config file validity error"
    }
