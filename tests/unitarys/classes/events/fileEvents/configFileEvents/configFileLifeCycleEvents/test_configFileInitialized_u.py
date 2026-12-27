"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileInitialized
    target = ConfigFileTarget()
    mothers = (FileInitialized, ConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "configFileLifeCycleEvent",
        "event": "config file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file initialized event",
        "classDescription": "class contained all basic information/functinality of a config file initialized event"
    }
