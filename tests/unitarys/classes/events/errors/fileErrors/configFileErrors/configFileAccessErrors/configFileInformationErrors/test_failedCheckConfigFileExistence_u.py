"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileExistence
    target = ConfigFileTarget()
    mothers = (FailedCheckFileExistence, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check config file existence error"
    }
