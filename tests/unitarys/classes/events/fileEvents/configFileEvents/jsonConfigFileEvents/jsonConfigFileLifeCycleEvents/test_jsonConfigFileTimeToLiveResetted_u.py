"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTimeToLiveResetted
    target = JsonConfigFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (JsonFileTimeToLiveResetted, ConfigFileTimeToLiveResetted, JsonConfigFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a json config file time to live resetted event"
    }
