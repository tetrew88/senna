"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFilePriorityError
    target = ConfigFileTarget()
    mothers = (FilePriorityError, ConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "configFileStateError",
        "event": "config file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of config file priority error",
        "classDescription": "class contained all basic information/functinality of a config file priority error"
    }
