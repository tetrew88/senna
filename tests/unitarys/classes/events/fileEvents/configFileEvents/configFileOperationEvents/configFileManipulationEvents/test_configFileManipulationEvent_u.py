"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileManipulationEvent
    target = ConfigFileTarget()
    mothers = (FileManipulationEvent, ConfigFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "configFileManipulationEvent",
        "event": "config file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file manipulation event",
        "classDescription": "class contained all basic information/functinality of a config file manipulation event"
    }
