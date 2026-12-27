"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileLifeCycleEvent
    target = ConfigFileTarget()
    mothers = (FileLifeCycleEvent, ConfigFileEvent)
    defaultValues = {
        "eventType": "configFileLifeCycleEvent",
        "event": "config file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file life cycle event",
        "classDescription": "class contained all basic information/functinality of a config file life cycle event"
    }
