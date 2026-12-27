"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileCreated
    target = JsonConfigFileTarget()
    mothers = (JsonFileCreated, ConfigFileCreated, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file created event",
        "classDescription": "class contained all basic information/functinality of a json config file created event"
    }
