"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileEvent
    target = ConfigFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "configFileEvent",
        "event": "config file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file event",
        "classDescription": "class contained all basic information/functinality of all config file event of the core"
    }
