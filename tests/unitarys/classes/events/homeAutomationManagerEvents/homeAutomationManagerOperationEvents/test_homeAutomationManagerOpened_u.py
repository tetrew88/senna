"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerOpened
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerOperationEvent,)
    defaultValues = {
        "homeAutomationManagerAction": "open",
        "eventType": "homeAutomationManagerOperationEvent",
        "event": "home automation manager opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager opened event",
        "classDescription": "class contained all basic information/functinality of a home automation manager opened event"
    }