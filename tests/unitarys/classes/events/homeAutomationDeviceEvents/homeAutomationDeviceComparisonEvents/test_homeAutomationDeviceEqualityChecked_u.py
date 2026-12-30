"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = HomeAutomationDeviceEqualityChecked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonEvent",
        "event": "home automation device equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device equality checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device equality checked event"
    }
