"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_sennaHostChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SennaHostChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SennaHostChecksumVerified
    target = SennaHostTarget()
    mothers = (HostChecksumVerified, SennaHostAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaHostAccessEvent",
        "event": "senna host checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host checksum verified event",
        "classDescription": "class contained all basic information/functinality of a senna host checksum verified event"
    }
