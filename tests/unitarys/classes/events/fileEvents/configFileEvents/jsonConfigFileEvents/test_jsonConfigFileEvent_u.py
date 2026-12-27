"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileEvent, ConfigFileEvent)
    defaultValues = {
        "eventType": "jsonConfigFileEvent",
        "event": "json config file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file event",
        "classDescription": "class contained all basic information/functinality of all json config file event of the core"
    }
