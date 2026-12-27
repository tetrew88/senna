"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileStateEvent
    target = ConfigFileTarget()
    mothers = (FileStateEvent, ConfigFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "configFileStateEvent",
        "event": "config file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file state event",
        "classDescription": "class contained all basic information/functinality of a config file state event"
    }
