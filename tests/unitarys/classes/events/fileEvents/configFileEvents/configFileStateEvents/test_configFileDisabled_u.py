"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileDisabled
    target = ConfigFileTarget()
    mothers = (FileDisabled, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateEvent",
        "event": "config file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file disabled event",
        "classDescription": "class contained all basic information/functinality of a config file disabled event"
    }
