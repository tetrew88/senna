"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileTimeToLiveResetted
    target = ConfigFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, ConfigFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "configFileLifeCycleEvent",
        "event": "config file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a config file time to live resetted event"
    }
