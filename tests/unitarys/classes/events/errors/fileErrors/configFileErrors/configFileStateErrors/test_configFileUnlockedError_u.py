"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileUnlockedError
    target = ConfigFileTarget()
    mothers = (FileUnlockedError, ConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateError",
        "event": "config file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of config file unlocked error",
        "classDescription": "class contained all basic information/functinality of a config file unlocked error"
    }
