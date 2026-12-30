"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerDisabled
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager disabled event",
        "classDescription": "class contained all basic information/functinality of a home automation manager disabled event"
    }