"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileMoved
    target = ConfigFileTarget()
    mothers = (FileMoved, ConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "configFileManipulationEvent",
        "event": "config file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file moved event",
        "classDescription": "class contained all basic information/functinality of a config file moved event"
    }
