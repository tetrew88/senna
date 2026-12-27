"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileUpdated, ConfigFileUpdated, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file updated event",
        "classDescription": "class contained all basic information/functinality of a json config file updated event"
    }
