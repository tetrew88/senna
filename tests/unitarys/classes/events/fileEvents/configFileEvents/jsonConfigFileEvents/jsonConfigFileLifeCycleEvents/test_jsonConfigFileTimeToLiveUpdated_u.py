"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTimeToLiveUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a json config file time to live updated event"
    }
