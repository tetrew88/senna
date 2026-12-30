"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "homeAutomationManagerEvent",
        "event": "home automation manager event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager event",
        "classDescription": "class contained all basic information/functinality of all home automation manager event of the core"
    }