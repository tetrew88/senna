"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerStateEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassStateEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager state event",
        "classDescription": "class contained all basic information/functinality of a home automation manager state event"
    }