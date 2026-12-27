"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileStateChanged
    target = ConfigFileTarget()
    mothers = (FileStateChanged, ConfigFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "configFileStateEvent",
        "event": "config file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file state changed event",
        "classDescription": "class contained all basic information/functinality of a config file state changed event"
    }
