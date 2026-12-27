"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileCopied
    target = ConfigFileTarget()
    mothers = (FileCopied, ConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "configFileManipulationEvent",
        "event": "config file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file copied event",
        "classDescription": "class contained all basic information/functinality of a config file copied event"
    }
