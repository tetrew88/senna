"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerStateChanged
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager state changed event",
        "classDescription": "class contained all basic information/functinality of a home automation manager state changed event"
    }