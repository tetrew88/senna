"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceComparisonEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassComparisonEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonEvent",
        "event": "home automation device comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device comparison event",
        "classDescription": "class contained all basic information/functinality of a home automation device comparison event"
    }
