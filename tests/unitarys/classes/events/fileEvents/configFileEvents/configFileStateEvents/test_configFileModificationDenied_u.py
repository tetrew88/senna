"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileModificationDenied
    target = ConfigFileTarget()
    mothers = (FileModificationDenied, ConfigFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "configFileStateEvent",
        "event": "config file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of config file modification denied event",
        "classDescription": "class contained all basic information/functinality of a config file modification denied event"
    }
