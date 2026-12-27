"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.missingConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_missingConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MissingConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MissingConfigFileKeys
    target = ConfigFileTarget()
    mothers = (ConfigFileAccessError,)
    defaultValues = {
        "missingKeys": [],
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileAccessError",
        "event": "missing config file keys",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of missing config file keys error",
        "classDescription": "class contained all basic information/functinality of a missing config file keys error"
    }
