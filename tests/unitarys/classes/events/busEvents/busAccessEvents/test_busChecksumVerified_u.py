"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_busChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the BusChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = BusChecksumVerified
    target = BusTarget()
    mothers = (BusAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "busAccessEvent",
        "event": "bus checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus checksum verified event",
        "classDescription": "class contained all basic information/functinality of a bus checksum verified event"
    }
