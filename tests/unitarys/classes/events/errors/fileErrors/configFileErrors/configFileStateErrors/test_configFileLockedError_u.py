"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileLockedError
    target = ConfigFileTarget()
    mothers = (FileLockedError, ConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateError",
        "event": "config file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of config file locked error",
        "classDescription": "class contained all basic information/functinality of a config file locked error"
    }
