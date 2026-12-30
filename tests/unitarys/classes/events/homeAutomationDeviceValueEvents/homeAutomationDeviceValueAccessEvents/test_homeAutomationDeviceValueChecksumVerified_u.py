"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HomeAutomationDeviceValueChecksumVerified
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceValueAccessEvent",
        "event": "home automation device value checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value checksum verified event",
        "classDescription": "class contained all basic information/functinality of a home automation device value checksum verified event"
    }
