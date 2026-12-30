"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HomeAutomationDeviceChecksumVerified
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceAccessEvent",
        "event": "home automation device checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device checksum verified event",
        "classDescription": "class contained all basic information/functinality of a home automation device checksum verified event"
    }
