"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileStateError
    target = ConfigFileTarget()
    mothers = (FileStateError, ConfigFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "configFileStateError",
        "event": "config file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file state error",
        "classDescription": "class contained all basic information/functinality of all config file state error of the core"
    }
