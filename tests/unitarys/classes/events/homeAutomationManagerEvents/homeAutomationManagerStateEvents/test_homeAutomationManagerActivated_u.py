"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerActivated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager activated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager activated event"
    }