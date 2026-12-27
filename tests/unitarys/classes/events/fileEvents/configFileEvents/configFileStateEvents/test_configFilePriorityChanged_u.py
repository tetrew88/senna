"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFilePriorityChanged
    target = ConfigFileTarget()
    mothers = (FilePriorityChanged, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "configFileStateEvent",
        "event": "config file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file priority changed event",
        "classDescription": "class contained all basic information/functinality of a config file priority changed event"
    }
