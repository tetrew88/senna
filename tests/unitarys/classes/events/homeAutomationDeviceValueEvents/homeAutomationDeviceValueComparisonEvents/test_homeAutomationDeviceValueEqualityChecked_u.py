"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HomeAutomationDeviceValueEqualityChecked
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonEvent",
        "event": "home automation device value equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value equality checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device value equality checked event"
    }
