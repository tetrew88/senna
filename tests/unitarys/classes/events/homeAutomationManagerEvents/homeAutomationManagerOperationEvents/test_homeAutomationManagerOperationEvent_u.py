"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerOperationEvent
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerEvent,)
    defaultValues = {
        "homeAutomationManagerAction": "",
        "eventType": "homeAutomationManagerOperationEvent",
        "event": "home automation manager operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager operation event",
        "classDescription": "class contained all basic information/functinality of all home automation manager operation event of the core"
    }