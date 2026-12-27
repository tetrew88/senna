"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileReadOnlyError
    target = ConfigFileTarget()
    mothers = (FileReadOnlyError, ConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateError",
        "event": "config file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of config file read only error",
        "classDescription": "class contained all basic information/functinality of a config file read only error"
    }
