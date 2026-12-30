"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerInitialized
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager initialized event",
        "classDescription": "class contained all basic information/functinality of a home automation manager initialized event"
    }