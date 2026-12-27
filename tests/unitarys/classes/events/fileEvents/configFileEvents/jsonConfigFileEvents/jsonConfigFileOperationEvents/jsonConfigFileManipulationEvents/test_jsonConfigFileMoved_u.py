"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileMoved
    target = JsonConfigFileTarget()
    mothers = (JsonFileMoved, ConfigFileMoved, JsonConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "jsonConfigFileManipulationEvent",
        "event": "json config file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file moved event",
        "classDescription": "class contained all basic information/functinality of a json config file moved event"
    }
