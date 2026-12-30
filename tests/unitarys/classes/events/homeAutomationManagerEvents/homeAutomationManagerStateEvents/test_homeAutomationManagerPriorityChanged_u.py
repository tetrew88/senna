"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerPriorityChanged
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager priority changed event",
        "classDescription": "class contained all basic information/functinality of a home automation manager priority changed event"
    }