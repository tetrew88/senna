"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileDeleted
    target = JsonConfigFileTarget()
    mothers = (JsonFileDeleted, ConfigFileDeleted, JsonConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonConfigFileManipulationEvent",
        "event": "json config file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file deleted event",
        "classDescription": "class contained all basic information/functinality of a json config file deleted event"
    }
