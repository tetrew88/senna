"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileDeleted
    target = ConfigFileTarget()
    mothers = (FileDeleted, ConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "configFileManipulationEvent",
        "event": "config file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file deleted event",
        "classDescription": "class contained all basic information/functinality of a config file deleted event"
    }
