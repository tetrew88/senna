"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_systemChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SystemChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SystemChecksumVerified
    target = SystemTarget()
    mothers = (SystemAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemAccessEvent",
        "event": "system checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system checksum verified event",
        "classDescription": "class contained all basic information/functinality of a system checksum verified event"
    }
