"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileUnlocked
    target = ConfigFileTarget()
    mothers = (FileUnlocked, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateEvent",
        "event": "config file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file unlocked event",
        "classDescription": "class contained all basic information/functinality of a config file unlocked event"
    }
