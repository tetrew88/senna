"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_timerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the TimerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = TimerChecksumVerified
    target = TimerTarget()
    mothers = (TimerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "timerAccessEvent",
        "event": "timer checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer checksum verified event",
        "classDescription": "class contained all basic information/functinality of a timer checksum verified event"
    }
