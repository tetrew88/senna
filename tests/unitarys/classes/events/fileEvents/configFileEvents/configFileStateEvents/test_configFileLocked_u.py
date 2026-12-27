"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileLocked
    target = ConfigFileTarget()
    mothers = (FileLocked, ConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateEvent",
        "event": "config file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file locked event",
        "classDescription": "class contained all basic information/functinality of a config file locked event"
    }
