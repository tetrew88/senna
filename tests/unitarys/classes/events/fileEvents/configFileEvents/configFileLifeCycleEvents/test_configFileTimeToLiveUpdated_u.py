"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTimeToLiveUpdated
    target = ConfigFileTarget()
    mothers = (FileTimeToLiveUpdated, ConfigFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "configFileLifeCycleEvent",
        "event": "config file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a config file time to live updated event"
    }
