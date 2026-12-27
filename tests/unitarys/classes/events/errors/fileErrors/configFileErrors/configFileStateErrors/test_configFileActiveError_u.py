"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileActiveError
    target = ConfigFileTarget()
    mothers = (FileActiveError, ConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateError",
        "event": "config file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of config file active error",
        "classDescription": "class contained all basic information/functinality of a config file active error"
    }
