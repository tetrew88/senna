"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileRenamed
    target = JsonConfigFileTarget()
    mothers = (JsonFileRenamed, ConfigFileRenamed, JsonConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonConfigFileManipulationEvent",
        "event": "json config file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file renamed event",
        "classDescription": "class contained all basic information/functinality of a json config file renamed event"
    }
