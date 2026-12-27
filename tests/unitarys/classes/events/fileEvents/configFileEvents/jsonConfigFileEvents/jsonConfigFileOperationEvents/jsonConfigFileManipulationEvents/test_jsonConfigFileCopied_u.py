"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileCopied
    target = JsonConfigFileTarget()
    mothers = (JsonFileCopied, ConfigFileCopied, JsonConfigFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonConfigFileManipulationEvent",
        "event": "json config file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file copied event",
        "classDescription": "class contained all basic information/functinality of a json config file copied event"
    }
