"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerExpired
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager expired event",
        "classDescription": "class contained all basic information/functinality of a home automation manager expired event"
    }