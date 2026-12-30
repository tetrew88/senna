"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceValueComparisonEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassComparisonEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonEvent",
        "event": "home automation device value comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value comparison event",
        "classDescription": "class contained all basic information/functinality of a home automation device value comparison event"
    }
