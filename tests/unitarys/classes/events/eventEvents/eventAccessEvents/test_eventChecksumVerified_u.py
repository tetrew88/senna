"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_eventChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the EventChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = EventChecksumVerified
    target = EventTarget()
    mothers = (EventAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventAccessEvent",
        "event": "event checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event checksum verified event",
        "classDescription": "class contained all basic information/functinality of an event checksum verified event"
    }
