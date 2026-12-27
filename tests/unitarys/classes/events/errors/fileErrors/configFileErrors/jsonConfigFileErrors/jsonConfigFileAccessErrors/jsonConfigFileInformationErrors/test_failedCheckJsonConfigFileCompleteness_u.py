"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileCompleteness_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileCompleteness

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileCompleteness
    target = JsonConfigFileTarget()
    mothers = (FailedCheckConfigFileCompleteness, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file completeness",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file completeness error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file completeness error"
    }
