"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HomeAutomationManagerChecksumVerified
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationManagerAccessEvent",
        "event": "home automation manager checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager checksum verified event",
        "classDescription": "class contained all basic information/functinality of a home automation manager checksum verified event"
    }