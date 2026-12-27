"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileExecutability
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileExecutability, FailedCheckConfigFileExecutability, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file executability error"
    }
