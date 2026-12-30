"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTimeToLiveUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager time to live updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager time to live updated event"
    }