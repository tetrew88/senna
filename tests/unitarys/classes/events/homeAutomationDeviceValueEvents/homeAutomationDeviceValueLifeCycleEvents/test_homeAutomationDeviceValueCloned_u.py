"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCloned import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HomeAutomationDeviceValueCloned
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value cloned event",
        "classDescription": "class contained all basic information/functinality of a home automation device value cloned event"
    }
