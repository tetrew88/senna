"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonConfigFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonConfigFileValidity
    target = JsonConfigFileTarget()
    mothers = (FailedCheckJsonFileValidity, FailedCheckConfigFileValidity, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed check json config file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json config file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check json config file validity error"
    }
