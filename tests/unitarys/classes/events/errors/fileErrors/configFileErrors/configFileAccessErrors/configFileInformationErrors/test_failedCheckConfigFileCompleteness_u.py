"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckConfigFileCompleteness_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckConfigFileCompleteness

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckConfigFileCompleteness
    target = ConfigFileTarget()
    mothers = (ConfigFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileInformationError",
        "event": "failed check config file completeness",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check config file completeness error",
        "classDescription": "class contained all basic information/functinality of a failed check config file completeness error"
    }
