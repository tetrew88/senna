"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileReadability
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileReadability, FailedCheckConfigFileReadability, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file readability error"
    }
