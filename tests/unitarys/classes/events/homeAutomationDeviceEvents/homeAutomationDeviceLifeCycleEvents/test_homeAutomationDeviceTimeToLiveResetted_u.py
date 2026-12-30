"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTimeToLiveResetted
    target = HomeAutomationDeviceTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HomeAutomationDeviceTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a home automation device time to live resetted event"
    }
