"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileInactiveError
    target = ConfigFileTarget()
    mothers = (FileInactiveError, ConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateError",
        "event": "config file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of config file inactive error",
        "classDescription": "class contained all basic information/functinality of a config file inactive error"
    }
