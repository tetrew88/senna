"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCloned import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HomeAutomationDeviceCloned
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device cloned event",
        "classDescription": "class contained all basic information/functinality of a home automation device cloned event"
    }
