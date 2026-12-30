"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTimeToLiveResetted
    target = HomeAutomationManagerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HomeAutomationManagerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a home automation manager time to live resetted event"
    }