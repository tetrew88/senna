"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveResetted
    target = HomeAutomationDeviceValueTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HomeAutomationDeviceValueTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a home automation device value time to live resetted event"
    }
