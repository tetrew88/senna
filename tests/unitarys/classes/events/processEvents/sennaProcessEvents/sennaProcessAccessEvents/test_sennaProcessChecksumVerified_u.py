"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SennaProcessChecksumVerified
    target = SennaProcessTarget()
    mothers = (ProcessChecksumVerified, SennaProcessAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaProcessAccessEvent",
        "event": "senna process checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process checksum verified event",
        "classDescription": "class contained all basic information/functinality of a senna process checksum verified event"
    }
