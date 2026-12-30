"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HomeAutomationManagerEqualityChecked
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonEvent",
        "event": "home automation manager equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager equality checked event",
        "classDescription": "class contained all basic information/functinality of a home automation manager equality checked event"
    }