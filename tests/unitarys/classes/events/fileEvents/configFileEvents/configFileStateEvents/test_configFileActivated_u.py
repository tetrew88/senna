"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileActivated
    target = ConfigFileTarget()
    mothers = (FileActivated, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateEvent",
        "event": "config file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file activated event",
        "classDescription": "class contained all basic information/functinality of a config file activated event"
    }
