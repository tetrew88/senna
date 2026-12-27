"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileRenamed
    target = ConfigFileTarget()
    mothers = (FileRenamed, ConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "configFileManipulationEvent",
        "event": "config file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file renamed event",
        "classDescription": "class contained all basic information/functinality of a config file renamed event"
    }
