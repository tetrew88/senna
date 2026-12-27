"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileManipulationEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileManipulationEvent, ConfigFileManipulationEvent, JsonConfigFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonConfigFileManipulationEvent",
        "event": "json config file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file manipulation event",
        "classDescription": "class contained all basic information/functinality of a json config file manipulation event"
    }
