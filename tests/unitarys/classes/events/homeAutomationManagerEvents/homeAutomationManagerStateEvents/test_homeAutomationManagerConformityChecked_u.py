"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerConformityChecked
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager conformity checked event",
        "classDescription": "class contained all basic information/functinality of a home automation manager conformity checked event"
    }