"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HomeAutomationManagerCloned
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager cloned event",
        "classDescription": "class contained all basic information/functinality of a home automation manager cloned event"
    }