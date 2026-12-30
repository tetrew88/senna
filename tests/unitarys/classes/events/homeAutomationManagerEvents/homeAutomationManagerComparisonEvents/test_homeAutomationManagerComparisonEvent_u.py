"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationManagerComparisonEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassComparisonEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonEvent",
        "event": "home automation manager comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager comparison event",
        "classDescription": "class contained all basic information/functinality of a home automation manager comparison event"
    }