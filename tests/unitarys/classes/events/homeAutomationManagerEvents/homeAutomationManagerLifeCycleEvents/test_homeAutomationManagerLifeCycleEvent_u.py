"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerLifeCycleEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassLifeCycleEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager life cycle event",
        "classDescription": "class contained all basic information/functinality of a home automation manager life cycle event"
    }