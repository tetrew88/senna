"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileExpired
    target = ConfigFileTarget()
    mothers = (FileExpired, ConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "configFileLifeCycleEvent",
        "event": "config file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file expired event",
        "classDescription": "class contained all basic information/functinality of a config file expired event"
    }
